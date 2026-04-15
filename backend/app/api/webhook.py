import stripe
from fastapi import APIRouter, Request, HTTPException, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.subscription import Subscription

router = APIRouter()


endpoint_secret = "whsec_fcd66ec966fb0d5197fd63764b26cf81d56ea92805ca467793da62ed54b978c5"


@router.post("/webhook")
async def stripe_webhook(request: Request, db: Session = Depends(get_db)):
    print("🔥 Webhook received")  # Debug log

    payload = await request.body()
    sig_header = request.headers.get("stripe-signature")

    # ✅ Check signature exists
    if sig_header is None:
        raise HTTPException(status_code=400, detail="Missing Stripe signature")

    # ✅ Verify webhook
    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, endpoint_secret
        )
    except stripe.error.SignatureVerificationError:
        raise HTTPException(status_code=400, detail="Invalid signature")
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    print("✅ Event received:", event["type"])

    # 🔥 HANDLE EVENTS

    # ✅ Checkout completed → Activate subscription
    if event["type"] == "checkout.session.completed":
        session = event["data"]["object"]

        customer_id = session.get("customer")

        sub = db.query(Subscription).filter(
            Subscription.stripe_customer_id == customer_id
        ).first()

        if sub:
            sub.plan = "pro"
            sub.status = "active"
            db.commit()
            print("✅ Subscription activated")

    # ❌ Subscription canceled
    elif event["type"] == "customer.subscription.deleted":
        data = event["data"]["object"]

        sub = db.query(Subscription).filter(
            Subscription.stripe_subscription_id == data["id"]
        ).first()

        if sub:
            sub.status = "canceled"
            db.commit()
            print("⚠️ Subscription canceled")

    # ❌ Payment failed
    elif event["type"] == "invoice.payment_failed":
        data = event["data"]["object"]

        sub = db.query(Subscription).filter(
            Subscription.stripe_customer_id == data["customer"]
        ).first()

        if sub:
            sub.status = "past_due"
            db.commit()
            print("⚠️ Payment failed")

    return {"status": "success"}
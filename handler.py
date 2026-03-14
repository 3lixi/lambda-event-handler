import re

def handler(event, context=None):

    if not isinstance(event, dict):
        return {
            "status": "error",
            "message": "Invalid event structure",
            "data": {},
            "errors": ["Event must be a JSON object"]
        }

    event_type = event.get("type")

    if event_type == "USER_SIGNUP":
        return handle_user_signup(event)

    elif event_type == "PAYMENT":
        return handle_payment(event)

    elif event_type == "FILE_UPLOAD":
        return handle_file_upload(event)

    else:
        return {
            "status": "error",
            "message": "Unknown event type",
            "data": {},
            "errors": ["Unsupported event type"]
        }


def valid_email(email):
    if not isinstance(email, str):
        return False
    return "@" in email and "." in email


def handle_user_signup(event):

    errors = []

    user_id = event.get("user_id")
    email = event.get("email")
    plan = event.get("plan")

    if not isinstance(user_id, int):
        errors.append("Invalid user_id")

    if not valid_email(email):
        errors.append("Invalid email")

    if not isinstance(plan, str) or plan.lower() not in ["free", "pro", "edu"]:
        errors.append("Invalid plan")

    if errors:
        return {
            "status": "error",
            "message": "Signup validation failed",
            "data": {},
            "errors": errors
        }

    email = email.lower()
    plan = plan.lower()

    return {
        "status": "ok",
        "message": "Signup processed",
        "data": {
            "user_id": user_id,
            "email": email,
            "plan": plan,
            "welcome_email_subject": f"Welcome to the {plan} plan!"
        },
        "errors": []
    }


def handle_payment(event):

    errors = []

    payment_id = event.get("payment_id")
    user_id = event.get("user_id")
    amount = event.get("amount")
    currency = event.get("currency")

    if not isinstance(payment_id, str):
        errors.append("Invalid payment_id")

    if not isinstance(user_id, int):
        errors.append("Invalid user_id")

    if not isinstance(amount, (int, float)) or amount <= 0:
        errors.append("Invalid amount")

    if not isinstance(currency, str) or currency.upper() not in ["BHD", "USD", "EUR"]:
        errors.append("Invalid currency")

    if errors:
        return {
            "status": "error",
            "message": "Payment validation failed",
            "data": {},
            "errors": errors
        }

    currency = currency.upper()
    amount = round(float(amount), 3)

    fee = round(amount * 0.02, 3)
    net_amount = round(amount - fee, 3)

    return {
        "status": "ok",
        "message": "Payment processed",
        "data": {
            "payment_id": payment_id,
            "user_id": user_id,
            "amount": amount,
            "currency": currency,
            "fee": fee,
            "net_amount": net_amount
        },
        "errors": []
    }


def handle_file_upload(event):

    errors = []

    file_name = event.get("file_name")
    size_bytes = event.get("size_bytes")
    bucket = event.get("bucket")
    uploader = event.get("uploader")

    if not isinstance(file_name, str):
        errors.append("Invalid file_name")

    if not isinstance(size_bytes, int) or size_bytes < 0:
        errors.append("Invalid size_bytes")

    if not isinstance(bucket, str):
        errors.append("Invalid bucket")

    if not valid_email(uploader):
        errors.append("Invalid uploader")

    if errors:
        return {
            "status": "error",
            "message": "Upload validation failed",
            "data": {},
            "errors": errors
        }

    file_name = file_name.strip()
    bucket = bucket.lower()
    uploader = uploader.lower()

    if size_bytes < 1000000:
        storage_class = "STANDARD"
    elif size_bytes < 50000000:
        storage_class = "STANDARD_IA"
    else:
        storage_class = "GLACIER"

    return {
        "status": "ok",
        "message": "Upload processed",
        "data": {
            "file_name": file_name,
            "size_bytes": size_bytes,
            "bucket": bucket,
            "uploader": uploader,
            "storage_class": storage_class
        },
        "errors": []
    }

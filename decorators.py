# Decorator
def check_payment(func):
    def wrapper(status):
        if status.lower() == "completed":
            print("✅ Payment Completed")
        elif status.lower() == "pending":
            print("⏳ Payment Pending")
        elif status.lower() == "failed":
            print("❌ Payment Failed")
        else:
            print("⚠ Invalid Payment Status")

        func(status)
    return wrapper


@check_payment
def payment(status):
    print("Payment status checked successfully.")


# User Input
status = input("Enter payment status (Completed/Pending/Failed): ")
payment(status)
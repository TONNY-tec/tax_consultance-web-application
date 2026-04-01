import africastalking
from django.conf import settings

# Initialize the SDK
username = settings.AFRICASTALKING_USERNAME
api_key = settings.AFRICASTALKING_API_KEY
africastalking.initialize(username, api_key)

# Initialize the SMS service
sms = africastalking.SMS

def send_live_sms(phone_number, message):
    """
    Sends a real SMS via Africa's Talking.
    Note: phone_number must be in international format (e.g., +254712345678)
    """
    try:
        # We use a list because AT can send to multiple recipients at once
        response = sms.send(message, [str(phone_number)])
        print(f"SMS Response: {response}")
        return response
    except Exception as e:
        print(f"Encountered an error while sending SMS: {e}")
        return None
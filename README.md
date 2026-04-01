# Tax Consulting - Management System

A Django-based platform for managing tax consultations and career applications, featuring automated client notifications via Email and SMS.

## 🚀 Features
- **Consultation Booking:** Clients can request services with urgency levels.
- **Admin Dashboard:** Triage, review, and delete consultation requests.
- **Automated Notifications:** - Real-time **Email** confirmations (via SMTP).
  - Real-time **SMS** alerts (via Africa's Talking) upon booking and handling.
- **Career Portal:** Dynamic job listings with direct email application instructions.

## 🛠️ Setup Instructions

### 1. Environment Variables
Create a `.env` file in the root directory and add your credentials:
```text
# Django Secret
SECRET_KEY=your_django_secret_key

# Email Settings (Gmail App Password)
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your_16_digit_app_password

# Africa's Talking SMS Settings
AFRICASTALKING_USERNAME=your_username_or_sandbox
AFRICASTALKING_API_KEY=your_at_api_key

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Database Migrations
python manage.py makemigrations
python manage.py migrate

# Start Server
python manage.py runserver


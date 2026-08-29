"""Configuration for Dhamma Nagajjuna Chatbot"""
import os
from dotenv import load_dotenv

load_dotenv()

# Center Information
CENTER_NAME = "Dhamma Nāgājjuna Vipassana International Meditation Centre"
CENTER_LOCATION = "Hill Colony, Nagarjunasagar, Nalgonda District, Telangana - 508 202, India"
CENTER_EMAIL = "info@nagajjuna.dhamma.org"
CENTER_WEBSITE = "www.nagajjuna.dhamma.org"
REGISTRATION_WEBSITE = "www.dhamma.org/en/schedules/schnagajjuna"

# Contact Information
CONTACT_GENERAL = "+91 93484-56780"
CONTACT_REGISTRATION = ["+91 94401-39329", "+91 94915-52288"]
CONTACT_STATUS_WHATSAPP = "+91 9152233688"
REGISTRATION_HOURS = "10:00 AM - 1:00 PM"

# Twilio Configuration
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_WHATSAPP_NUMBER = os.getenv("TWILIO_WHATSAPP_NUMBER", "whatsapp:+14155552671")

# Anthropic API
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

# Flask Configuration
FLASK_ENV = os.getenv("FLASK_ENV", "production")
DEBUG = FLASK_ENV == "development"
PORT = int(os.getenv("PORT", 5000))

# Chatbot Configuration
CONVERSATION_HISTORY_LIMIT = 10  # Number of messages to keep in context
ENABLE_CLAUDE_API = bool(ANTHROPIC_API_KEY)  # Use Claude API if available

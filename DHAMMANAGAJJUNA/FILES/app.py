"""Flask Application for Dhamma Nagajjuna Chatbot"""
from flask import Flask, request, jsonify
from flask_cors import CORS
from twilio.rest import Client
from twilio.twiml.messaging_response import MessagingResponse
import json
from config import (
    TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_WHATSAPP_NUMBER,
    DEBUG, PORT, CENTER_NAME
)
from chatbot import bot

app = Flask(__name__)
CORS(app)

# Initialize Twilio client
if TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN:
    twilio_client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
else:
    twilio_client = None

# Store user conversations
user_conversations = {}

@app.route("/", methods=["GET"])
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "service": CENTER_NAME,
        "version": "1.0.0"
    }), 200

@app.route("/chat", methods=["POST"])
def chat():
    """Web chat API endpoint"""
    try:
        data = request.get_json()
        user_message = data.get("message", "").strip()
        user_id = data.get("user_id", "web_user")

        if not user_message:
            return jsonify({"error": "Empty message"}), 400

        # Get response from chatbot
        response = bot.process_message(user_message, user_id)

        return jsonify({
            "message": response,
            "success": True
        }), 200

    except Exception as e:
        print(f"Chat API error: {e}")
        return jsonify({
            "error": "An error occurred processing your message",
            "success": False
        }), 500

@app.route("/whatsapp", methods=["POST"])
def whatsapp_webhook():
    """Twilio WhatsApp webhook endpoint"""
    try:
        # Get incoming message
        incoming_msg = request.values.get("Body", "").strip()
        sender = request.values.get("From", "")  # Format: whatsapp:+country_code_number

        if not incoming_msg:
            return jsonify({"error": "No message"}), 400

        # Extract user ID from sender (remove 'whatsapp:' prefix)
        user_id = sender.replace("whatsapp:", "")

        # Get response from chatbot
        response_text = bot.process_message(incoming_msg, user_id)

        # Send response back via Twilio
        send_whatsapp_message(sender, response_text)

        # Return TwiML response (required by Twilio)
        resp = MessagingResponse()
        resp.message(response_text)
        return str(resp), 200

    except Exception as e:
        print(f"WhatsApp webhook error: {e}")
        return jsonify({"error": "Error processing message"}), 500

@app.route("/whatsapp/send", methods=["POST"])
def send_whatsapp_api():
    """API endpoint to manually send WhatsApp messages"""
    if not twilio_client:
        return jsonify({"error": "Twilio not configured"}), 400

    try:
        data = request.get_json()
        to_number = data.get("to")  # Format: +country_code_number
        message = data.get("message")

        if not to_number or not message:
            return jsonify({"error": "Missing 'to' or 'message'"}), 400

        # Format number for Twilio
        whatsapp_to = f"whatsapp:{to_number}"

        msg = twilio_client.messages.create(
            from_=TWILIO_WHATSAPP_NUMBER,
            to=whatsapp_to,
            body=message
        )

        return jsonify({
            "success": True,
            "message_sid": msg.sid
        }), 200

    except Exception as e:
        print(f"Send WhatsApp error: {e}")
        return jsonify({"error": str(e)}), 500

def send_whatsapp_message(to_number: str, message: str):
    """Send WhatsApp message via Twilio"""
    if not twilio_client:
        print("Twilio not configured, skipping message send")
        return

    try:
        msg = twilio_client.messages.create(
            from_=TWILIO_WHATSAPP_NUMBER,
            to=to_number,
            body=message
        )
        print(f"WhatsApp message sent: {msg.sid}")
    except Exception as e:
        print(f"Error sending WhatsApp message: {e}")

@app.route("/reset", methods=["POST"])
def reset_chat():
    """Reset conversation for testing"""
    bot.reset_conversation()
    return jsonify({"message": "Conversation reset", "success": True}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT, debug=DEBUG)

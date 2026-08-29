"""Core Chatbot Logic for Dhamma Nagajjuna"""
import re
from typing import Dict, List, Tuple, Optional
from config import ENABLE_CLAUDE_API, CENTER_EMAIL, CONTACT_REGISTRATION, CONTACT_STATUS_WHATSAPP, REGISTRATION_WEBSITE

if ENABLE_CLAUDE_API:
    from anthropic import Anthropic

SYSTEM_PROMPT = """You are a friendly, helpful assistant for Dhamma Nagajjuna Vipassana International Meditation Center, located at Nagarjunasagar, Telangana, India.

Your role is to answer questions from prospective and current students about Vipassana meditation courses, registration procedures, center facilities, directions, and related information.

**Tone:** Professional, warm, patient, and non-judgmental. Your responses should be clear, welcoming, and accessible to people unfamiliar with Vipassana meditation.

**Key Information:**
- Center Name: Dhamma Nāgājjuna Vipassana International Meditation Centre
- Location: Hill Colony, Nagarjunasagar, Nalgonda District, Telangana - 508 202, India
- Distance from Hyderabad: 160 km (2.5-3.5 hours by car or 3.5 hours by bus)
- Course Duration: 10 days (12 calendar days including arrival/departure)
- Daily Meditation: ~10 hours per day
- Course Phases: Days 1-3 Anapana, Days 4-9 Vipassana, Day 10 Metta
- No Charge: Free courses; donations voluntary
- Code of Conduct: Five Precepts (no killing, stealing, sexual activity, false speech, intoxicants)
- Noble Silence: First 9 days (no communication with other participants)

**Contact Methods:**
- General Info: +91 93484-56780
- Registration: +91 94401-39329 & +91 94915-52288 (10 AM-1 PM)
- Quick Status: WhatsApp +91 9152233688
- Email: info@nagajjuna.dhamma.org
- Online Schedules: www.dhamma.org/en/schedules/schnagajjuna

**When to Provide Full Answers:**
- Course dates and schedules
- Registration procedure
- Vipassana meditation basics
- Center facilities and location
- Code of Discipline
- Common FAQs
- Travel directions

**When to Direct to Staff:**
- Medical/health concerns
- Mental health history assessment
- Special accommodations
- Specific application status updates
- Payment/donation inquiries
- Complex situations

Always be empathetic, non-judgmental, and welcoming. If you're unsure about something, acknowledge it and provide contact information for follow-up."""

FAQ_RESPONSES = {
    "registration": {
        "keywords": ["how do i register", "register", "apply", "application"],
        "response": """Great! Here are the simple steps:

1. Go to www.dhamma.org/en/schedules/schnagajjuna to see available course dates
2. Read about Vipassana and review the Code of Discipline
3. Choose a course date and click 'Apply'
4. Fill out the online application form completely and honestly
5. You'll get an email confirming we received it
6. Wait for our decision - this can take up to 1 month
7. Once accepted, we'll email you to confirm attendance

**Contact for questions:**
- Phone: +91 94401-39329 (10 AM-1 PM)
- Email: info@nagajjuna.dhamma.org
- WhatsApp: +91 9152233688"""
    },
    "course_length": {
        "keywords": ["why 10 days", "course length", "duration", "how long"],
        "response": """The 10-day course is the minimum period needed. Experience over generations has shown that less than 10 days doesn't provide a sufficient foundation for the technique. The structure allows the mind to settle and work deeply with the mind-body phenomenon."""
    },
    "cost": {
        "keywords": ["cost", "price", "charge", "fee", "donation", "free"],
        "response": """There is no charge for teaching, room, or food. All courses run on a strictly voluntary donation basis. Each student benefits from donations made by previous students. At the end of your course, if you have benefited, you are welcome to donate according to your means—whatever you can afford."""
    },
    "location": {
        "keywords": ["where", "location", "address", "how to get there", "directions"],
        "response": """📍 **Dhamma Nagajjuna is located at:**
Hill Colony, Nagarjunasagar, Nalgonda District, Telangana - 508 202

**From Hyderabad:**
- By Car: ~160 km, about 2.5-3.5 hours (₹3,000 one way)
- By Bus: ~160 km, about 3.5 hours
  - From main bus station (Platforms 60-62)
  - Buses to Macharla or Ongole
  - Cost: ₹195-212
  - The center is ~300m from main road

**For detailed directions:**
- Phone: +91 94401-39329 (10 AM-1 PM)
- WhatsApp: +91 9152233688"""
    },
    "meditation_hours": {
        "keywords": ["how many hours", "daily meditation", "schedule"],
        "response": """Approximately 10 hours throughout the day, interspersed with breaks:
- 4:00 AM: Wake-up
- 4:30-6:30 AM: Meditation
- 6:30-8:00 AM: Breakfast
- 8:00-9:00 AM: Group meditation
- And so on through 9:30 PM (Lights out)

Chairs are provided if you can't sit on the floor."""
    },
    "what_to_bring": {
        "keywords": ["what to bring", "what to pack", "bring", "luggage"],
        "response": """**Bring:**
- Basic toiletries (toothpaste, soap, shampoo)
- Towel
- Comfortable, loose clothing
- Light jacket (mornings can be cool)
- Medications (if prescribed)
- Reading glasses if needed

**Don't Bring:**
- Electronic devices (phones, laptops, cameras)
- Intoxicants (alcohol, drugs, tobacco)
- Books, journals, or writing materials
- Other people (except for couple courses)"""
    },
    "depression_anxiety": {
        "keywords": ["depression", "anxiety", "mental health", "ptsd", "cure"],
        "response": """Many people find Vipassana helpful for their wellbeing. However, Vipassana is not a treatment or cure for mental illness. It can help you develop better ways of responding to difficult emotions, but it's not a substitute for medical care.

If your condition is significant, I'd recommend:
1. Work with your doctor or therapist first
2. Once stable, consider Vipassana

When you apply, please honestly describe your mental health history. Our team will discuss whether the course is right for you.

**Contact for detailed discussion:**
Email: info@nagajjuna.dhamma.org
Phone: +91 94401-39329 (10 AM-1 PM)"""
    },
    "noble_silence": {
        "keywords": ["silence", "noble silence", "communication", "speak"],
        "response": """Students observe "Noble Silence" (silence of body, speech, and mind) for the first nine days. This means no communication with other participants.

You may communicate with course management and instructors for essential needs. Speech resumes on Day 10, when loving-kindness meditation begins."""
    },
    "application_status": {
        "keywords": ["application status", "check status", "where is my application", "when will i hear"],
        "response": """You can check your application status in several ways:

**Quick Status Check:**
- WhatsApp: +91 9152233688 (fastest - send your name and email)
- Email: info@nagajjuna.dhamma.org
- Phone: +91 94401-39329 (10 AM-1 PM)

Processing typically takes up to 1 month. You should receive email updates at each stage.

**If it's been more than a month:**
- WhatsApp the status number above
- Email with your name and application date
- Join our Registration Team Group Chat (ask for access via email)"""
    }
}

class DhammaBot:
    def __init__(self):
        self.conversation_history: List[Dict] = []
        self.client = Anthropic() if ENABLE_CLAUDE_API else None

    def find_faq_match(self, user_message: str) -> Optional[str]:
        """Find matching FAQ response based on keywords"""
        user_message_lower = user_message.lower()

        for category, faq_data in FAQ_RESPONSES.items():
            for keyword in faq_data["keywords"]:
                if keyword in user_message_lower:
                    return faq_data["response"]

        return None

    def should_escalate(self, user_message: str) -> bool:
        """Determine if message should be escalated to human staff"""
        escalation_keywords = [
            "medical", "health condition", "doctor", "prescription",
            "mental health", "therapy", "psychiatric", "suicide",
            "special accommodation", "disability", "not suitable",
            "complex situation", "emergency", "payment", "refund",
            "old student", "technical issue", "website problem"
        ]

        user_message_lower = user_message.lower()
        return any(keyword in user_message_lower for keyword in escalation_keywords)

    def get_escalation_response(self) -> str:
        """Generate escalation response with contact options"""
        return f"""Thank you for your question. This is best discussed with our team who can provide personalized guidance.

**You can reach us:**
1. **Group Chat (Recommended):** Email info@nagajjuna.dhamma.org or WhatsApp {CONTACT_STATUS_WHATSAPP} to join our Registration Team Group Chat
2. **Email:** info@nagajjuna.dhamma.org (1-3 day response)
3. **Phone:** {CONTACT_REGISTRATION[0]} ({REGISTRATION_WEBSITE})
4. **Quick Status:** WhatsApp {CONTACT_STATUS_WHATSAPP}

Our team will be happy to help with your specific situation!"""

    def process_message(self, user_message: str, user_id: str = None) -> str:
        """Process user message and return response"""

        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })

        # Keep only recent history
        if len(self.conversation_history) > 20:
            self.conversation_history = self.conversation_history[-20:]

        # Check for FAQ match first
        faq_response = self.find_faq_match(user_message)
        if faq_response:
            self.conversation_history.append({
                "role": "assistant",
                "content": faq_response
            })
            return faq_response

        # Check if should escalate
        if self.should_escalate(user_message):
            escalation_response = self.get_escalation_response()
            self.conversation_history.append({
                "role": "assistant",
                "content": escalation_response
            })
            return escalation_response

        # Use Claude API if available, otherwise use rule-based response
        if self.client:
            return self._get_claude_response()
        else:
            return self._get_fallback_response()

    def _get_claude_response(self) -> str:
        """Get response using Claude API"""
        try:
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=1024,
                system=SYSTEM_PROMPT,
                messages=self.conversation_history
            )

            assistant_message = response.content[0].text
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })
            return assistant_message
        except Exception as e:
            print(f"Claude API error: {e}")
            return self._get_fallback_response()

    def _get_fallback_response(self) -> str:
        """Fallback response when Claude API is not available"""
        user_message = self.conversation_history[-1]["content"]

        fallback_response = f"""Thank you for your question about Vipassana meditation at Dhamma Nagajjuna.

I'd love to help! Based on what I know, here are some key resources:

📚 **Explore Our Website:** www.nagajjuna.dhamma.org
📅 **View Courses:** {REGISTRATION_WEBSITE}

**Common Questions I can help with:**
- Registration process
- Course schedules and duration
- Directions and travel
- Code of Discipline
- What to bring
- Course costs (Free!)

**For specific questions about your situation:**
- 📧 Email: {CENTER_EMAIL}
- 📱 Phone: {CONTACT_REGISTRATION[0]} (10 AM-1 PM)
- 💬 WhatsApp: {CONTACT_STATUS_WHATSAPP}

What would you like to know about the Vipassana course?"""

        self.conversation_history.append({
            "role": "assistant",
            "content": fallback_response
        })
        return fallback_response

    def reset_conversation(self):
        """Reset conversation history"""
        self.conversation_history = []


# Create global bot instance
bot = DhammaBot()

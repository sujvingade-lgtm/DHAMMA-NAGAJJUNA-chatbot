# Dhamma Nagajjuna Chatbot - Deployment Guide

Complete step-by-step guide to deploy the chatbot for WhatsApp and Web platforms.

---

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Local Development Setup](#local-development-setup)
3. [Twilio WhatsApp Integration](#twilio-whatsapp-integration)
4. [Web Chatbot Deployment](#web-chatbot-deployment)
5. [Production Deployment](#production-deployment)
6. [Testing](#testing)
7. [Troubleshooting](#troubleshooting)

---

## Prerequisites

### Required Accounts & Services
- ✅ **Twilio Account** (for WhatsApp) - [Sign up](https://www.twilio.com/try-twilio)
- ✅ **WhatsApp Business Account** (already have one)
- ✅ **Python 3.9+** or Docker installed
- ✅ **Git** for version control
- ✅ **Server hosting** (AWS, DigitalOcean, Heroku, Railway, etc.) - optional for web-only
- ✅ **Anthropic API Key** (optional - for Claude-powered responses)

### Local Requirements
```bash
# Install Python dependencies
pip install -r requirements.txt

# Or use Docker
docker --version  # Should be 20.10+
```

---

## Local Development Setup

### 1. Clone and Setup

```bash
# Create project directory
mkdir dhamma-chatbot && cd dhamma-chatbot

# Clone or copy files from repo
# (Files provided: requirements.txt, config.py, chatbot.py, app.py, chat_widget.html, .env.example)

# Copy environment template
cp .env.example .env
```

### 2. Configure Environment Variables

Edit `.env` file:

```env
# Twilio Configuration
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token_here
TWILIO_WHATSAPP_NUMBER=whatsapp:+1234567890

# Anthropic API (Optional)
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Flask Configuration
FLASK_ENV=development
PORT=5000
```

### 3. Install Dependencies

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install requirements
pip install -r requirements.txt
```

### 4. Run Locally

```bash
# Start the Flask app
python app.py

# App will be available at http://localhost:5000
```

Test the health endpoint:
```bash
curl http://localhost:5000/
```

---

## Twilio WhatsApp Integration

### Step 1: Get Twilio Credentials

1. **Go to Twilio Console:** https://www.twilio.com/console
2. **Find your Account SID & Auth Token** (top of dashboard)
3. **Verify your phone number** (if in trial mode)

### Step 2: Set Up WhatsApp Sandbox

1. Go to **Messaging → WhatsApp → Sandbox Settings**
   - URL for incoming messages: `https://your-server-url.com/whatsapp`
   - HTTP method: `POST`
   - Save

2. **Send test message** to WhatsApp number shown:
   - Message: `join <random-word>`
   - This activates your sandbox

### Step 3: Configure Environment

Add to `.env`:
```env
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token_here
TWILIO_WHATSAPP_NUMBER=whatsapp:+1234567890  # Provided by Twilio
```

### Step 4: Test WhatsApp Integration

```bash
# Send a test message to +1234567890 on WhatsApp
# The bot should respond automatically
```

### Upgrade to Production (WhatsApp Business Account)

When ready to go live:

1. **Complete Twilio verification** - Verify your business
2. **Request WhatsApp approval** - From Meta Business
3. **Update TWILIO_WHATSAPP_NUMBER** with your production number
4. **Update webhook URL** to production server

---

## Web Chatbot Deployment

### Option A: Embed on Website

1. **Copy `chat_widget.html`** to your website directory

2. **Update API endpoint** in `chat_widget.html`:
   ```javascript
   // Line ~290
   const API_ENDPOINT = 'https://your-server-url.com/chat';
   ```

3. **Add to your website** (in HTML footer or head):
   ```html
   <script src="https://your-server-url.com/static/chat_widget.html"></script>
   ```

   Or embed directly:
   ```html
   <iframe src="https://your-server-url.com/static/chat_widget.html" 
           style="width: 400px; height: 600px; border: none; border-radius: 12px;"></iframe>
   ```

4. **Test on your website**

### Option B: Standalone Chat Page

1. Host `chat_widget.html` on a web server
2. Share the URL: `https://your-server-url.com/chat`
3. Users can open it directly

---

## Production Deployment

### Option 1: Docker Deployment (Recommended)

#### Using Docker Locally
```bash
# Build image
docker build -t dhamma-chatbot .

# Run container
docker run -p 5000:5000 \
  -e TWILIO_ACCOUNT_SID=your_sid \
  -e TWILIO_AUTH_TOKEN=your_token \
  -e TWILIO_WHATSAPP_NUMBER=whatsapp:+1234567890 \
  dhamma-chatbot
```

#### Using Docker Compose
```bash
# Edit docker-compose.yml with your credentials
# Then run:
docker-compose up -d

# View logs
docker-compose logs -f dhamma-chatbot

# Stop
docker-compose down
```

### Option 2: Cloud Deployment

#### Heroku
```bash
# Login and create app
heroku login
heroku create dhamma-chatbot

# Set environment variables
heroku config:set TWILIO_ACCOUNT_SID=your_sid
heroku config:set TWILIO_AUTH_TOKEN=your_token
heroku config:set TWILIO_WHATSAPP_NUMBER=whatsapp:+1234567890
heroku config:set ANTHROPIC_API_KEY=your_key

# Deploy
git push heroku main

# Your app URL: https://dhamma-chatbot.herokuapp.com
```

#### Railway.app
```bash
# Install Railway CLI
# Connect GitHub repo
# Add environment variables in dashboard
# Railway auto-deploys on push

# Your app URL shown in dashboard
```

#### AWS EC2
```bash
# SSH into instance
ssh -i key.pem ec2-user@your-instance-ip

# Install Docker and docker-compose
sudo yum update -y
sudo yum install docker -y
sudo service docker start
sudo usermod -a -G docker ec2-user

# Clone repo and deploy
git clone your-repo
cd dhamma-chatbot
docker-compose up -d
```

#### DigitalOcean App Platform
1. **Connect GitHub** to DigitalOcean
2. **Create app from Dockerfile**
3. **Set environment variables** in settings
4. **Deploy** - auto-deploys on git push

### Option 3: Traditional Server

```bash
# SSH into server
ssh user@your-server-ip

# Install Python and dependencies
sudo apt update && sudo apt install python3-pip python3-venv
cd /var/www/dhamma-chatbot
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Install supervisor to keep app running
sudo apt install supervisor

# Create supervisor config at /etc/supervisor/conf.d/dhamma.conf:
[program:dhamma-chatbot]
directory=/var/www/dhamma-chatbot
command=/var/www/dhamma-chatbot/venv/bin/gunicorn --bind 0.0.0.0:5000 app:app
autostart=true
autorestart=true
redirect_stderr=true
stdout_logfile=/var/log/dhamma-chatbot.log

# Start supervisor
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start dhamma-chatbot

# Setup Nginx reverse proxy
sudo apt install nginx
# Configure nginx to proxy to localhost:5000
```

---

## Configuration by Platform

### For WhatsApp (Twilio)

**Webhook URL in Twilio Console:**
```
https://your-production-url.com/whatsapp
```

**Message Flow:**
1. User sends WhatsApp to your Twilio number
2. Twilio sends POST request to `/whatsapp` endpoint
3. Bot processes message
4. Bot sends response back via Twilio API
5. User receives response in WhatsApp

### For Website

**API Endpoint in chat_widget.html:**
```javascript
const API_ENDPOINT = 'https://your-production-url.com/chat';
```

**Message Flow:**
1. User types in web chat widget
2. JavaScript sends POST request to `/chat` endpoint
3. Bot processes message
4. Response returned as JSON
5. Widget displays response

---

## Testing

### Test via WhatsApp

```bash
# After deploying, send a message to your WhatsApp number:

# Test 1: Registration question
"How do I register?"
# Expected: Step-by-step registration instructions

# Test 2: Location question
"Where is the center?"
# Expected: Location with directions

# Test 3: Cost question
"Is there a charge for the course?"
# Expected: Free course, donations voluntary information

# Test 4: Complex query
"I have depression, can Vipassana help?"
# Expected: Escalation response with contact information
```

### Test Web Chat

```bash
# Open chat_widget.html in browser
# Or visit: https://your-server.com/chat_widget.html

# Test same queries as above
```

### API Test Commands

```bash
# Test web chat API
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "How do I register?", "user_id": "test_user"}'

# Test health endpoint
curl http://localhost:5000/

# Test WhatsApp send (manual)
curl -X POST http://localhost:5000/whatsapp/send \
  -H "Content-Type: application/json" \
  -d '{
    "to": "+91xxxxxxxxxx",
    "message": "Test message from Dhamma Nagajjuna chatbot"
  }'
```

---

## Monitoring & Maintenance

### View Logs

**Docker:**
```bash
docker logs -f dhamma-chatbot
```

**Traditional Server:**
```bash
tail -f /var/log/dhamma-chatbot.log
```

**Heroku:**
```bash
heroku logs --tail
```

### Monitor Performance

**Health Check Endpoint:**
```bash
curl https://your-server.com/
# Expected: {"status": "healthy", "service": "Dhamma Nāgājjuna...", "version": "1.0.0"}
```

### Update Configuration

To change settings:
1. Update environment variables
2. Restart the application
3. No code deployment needed

**Update Environment Variables:**

Heroku:
```bash
heroku config:set VARIABLE_NAME=new_value
```

Docker:
```bash
# Update .env and restart
docker-compose restart
```

---

## Troubleshooting

### WhatsApp Not Responding

**Problem:** Messages not being received/processed

**Solution:**
```bash
# 1. Check webhook URL in Twilio console
# 2. Verify TWILIO_WHATSAPP_NUMBER is correct
# 3. Check logs: docker logs -f dhamma-chatbot
# 4. Test with curl:
curl -X POST https://your-server.com/whatsapp \
  -d "Body=test&From=whatsapp:%2B91xxxxxxxxxx"
```

### Web Chat API Error

**Problem:** "Could not connect to server" in web widget

**Solution:**
```bash
# 1. Check API_ENDPOINT in chat_widget.html
# 2. Verify server is running
# 3. Check CORS is enabled (Flask-CORS installed)
# 4. Test API endpoint: curl https://your-server.com/chat
# 5. Check browser console for CORS errors
```

### High Response Time

**Problem:** Chatbot responds slowly

**Solution:**
```bash
# 1. If using Claude API, add ANTHROPIC_API_KEY to .env
# 2. Increase number of Gunicorn workers
# 3. Add caching for FAQ responses
# 4. Check server CPU/memory usage
```

### Bot Not Using Claude API

**Problem:** Getting generic responses instead of Claude responses

**Solution:**
```bash
# Add ANTHROPIC_API_KEY to .env:
ANTHROPIC_API_KEY=sk-ant-xxxxx
# Restart application
docker-compose restart
```

### Port Already in Use

```bash
# Find process on port 5000
lsof -i :5000
# Kill process
kill -9 <PID>
# Or use different port
PORT=5001 python app.py
```

---

## Performance Optimization

### Enable Response Caching
```python
# Add to config.py
CACHE_ENABLED = True
CACHE_TIMEOUT = 300  # 5 minutes
```

### Add Redis for Session Storage
```bash
pip install redis
# Configure in app.py for distributed deployments
```

### Rate Limiting
```python
# Add to app.py
from flask_limiter import Limiter
limiter = Limiter(app, default_limits=["100 per hour"])
```

---

## Support & Resources

### Twilio Documentation
- https://www.twilio.com/docs/whatsapp
- https://www.twilio.com/docs/messaging/quickstart/python

### Flask Documentation
- https://flask.palletsprojects.com/

### Deployment Resources
- Heroku: https://devcenter.heroku.com/
- Railway: https://docs.railway.app/
- DigitalOcean: https://docs.digitalocean.com/

### Anthropic API
- https://docs.anthropic.com/

---

## License & Attribution

Built for Dhamma Nagajjuna Vipassana International Meditation Center
Generated with Claude AI - August 2026

---

## Next Steps

1. ✅ Set up Twilio account and get credentials
2. ✅ Deploy to production server/platform
3. ✅ Configure webhook URL in Twilio
4. ✅ Test WhatsApp messages
5. ✅ Embed chat widget on website
6. ✅ Monitor logs and performance
7. ✅ Promote chatbot to course applicants

**Support Contact:**
- Center Email: info@nagajjuna.dhamma.org
- Registration Phone: +91 94401-39329
- Quick Status: +91 9152233688

# 🚀 START HERE - Dhammanagajjuna Chatbot Setup

**Your chatbot is ready to launch in 3 simple steps!**

---

## ✅ What You Have:

- ✅ Elasticsearch Cloud account (connected)
- ✅ OpenAI API key (configured)
- ✅ All Python code ready
- ✅ Complete configuration file

---

## 🎯 3-Step Launch:

### Step 1: Install Python Dependencies (1 minute)

```bash
pip install -r requirements.txt
```

Expected output:
```
Successfully installed elasticsearch-8.x.x openai-1.x.x langchain-0.x.x flask-2.x.x ...
```

### Step 2: Prepare Your Documents (Varies)

Create a folder and add your dhammanagajjuna documents:

```bash
# Create folder
mkdir -p sample_data

# Add your documents (choose what you have)
# - Plain text files (.txt)
# - PDF files (.pdf)  
# - Markdown files (.md)

# Examples:
cp /path/to/teachings.txt sample_data/
cp /path/to/philosophy.pdf sample_data/
cp /path/to/practices.md sample_data/
```

**Or if you're testing first:**
- Just run without documents
- The script will tell you what to do next

### Step 3: Launch the Chatbot! (30 seconds)

```bash
python dhammanagajjuna_chatbot_configured.py
```

You'll see output like:

```
============================================================
🚀 Dhammanagajjuna RAG Chatbot
============================================================

1️⃣  Connecting to Elasticsearch...
✅ Connected to Elasticsearch Cloud
   Version: 8.14.0
   Name: instance-0000000001

2️⃣  Setting up index...
✅ Created index: dhammanagajjuna-knowledge

3️⃣  Processing your documents...
[1/5] Processing: teachings.txt
  ✅ Created 42 chunks from this file
[2/5] Processing: philosophy.pdf
  ✅ Created 38 chunks from this file

4️⃣  Starting Flask API...

============================================================
✅ READY! Chatbot running at http://localhost:5000
============================================================

Endpoints:
  POST   /chat    - Ask a question
  GET    /health  - Health check
  GET    /stats   - Index statistics
```

**That's it! Your chatbot is running!** 🎉

---

## 💬 Test Your Chatbot

**Open a new terminal** and ask it questions:

### Option 1: Using curl (Quick test)

```bash
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "What is the core philosophy of Dhammanagajjuna?"}'
```

Example response:
```json
{
  "question": "What is the core philosophy of Dhammanagajjuna?",
  "answer": "Based on your teachings [1][2], Dhammanagajjuna emphasizes...",
  "sources": [
    {"title": "teachings", "url": "sample_data/teachings.txt", "score": 8.94},
    {"title": "philosophy", "url": "sample_data/philosophy.pdf", "score": 8.23}
  ],
  "conversation_turn": 1
}
```

### Option 2: Using Python test client

```bash
python test_chatbot.py
```

### Option 3: Health check

```bash
curl http://localhost:5000/health
```

---

## 📊 What's Happening Behind the Scenes:

```
Your Documents
      ↓
   Chunking (1000 chars per chunk)
      ↓
   Embedding (OpenAI text-embedding-3-small)
      ↓
   Elasticsearch Cloud Index
      ↓
User Question
      ↓
   Embed Question
      ↓
   Hybrid Search (keyword + semantic)
      ↓
   Retrieve Top-5 Chunks
      ↓
   GPT-4o-mini generates answer
      ↓
   Answer with [1][2] citations
```

---

## ⚙️ Configuration Files Explained:

| File | Purpose |
|------|---------|
| **dhammanagajjuna_chatbot_configured.py** | Main application - handles everything |
| **.env** | Your credentials (Elasticsearch + OpenAI) |
| **requirements.txt** | Python packages to install |
| **QUICK_START.md** | Detailed guide (this file) |

---

## 🐛 Troubleshooting:

### Error: "No module named 'elasticsearch'"
```bash
pip install -r requirements.txt
```

### Error: "Connection failed to Elasticsearch"
Check your .env file has correct:
- `ELASTICSEARCH_CLOUD_ID`
- `ELASTICSEARCH_API_KEY`

### Error: "OPENAI_API_KEY not set"
Your .env file has the key. Make sure it's there:
```bash
grep OPENAI_API_KEY .env
```

### Error: "No document files found"
Create sample_data folder and add documents:
```bash
mkdir -p sample_data
# Add your .txt, .pdf, or .md files
```

### Port 5000 already in use
Change the port in .env:
```
FLASK_PORT=5001
```

---

## 🎯 Next Steps After Launch:

1. **Test with your real questions** - Ask anything about your documents
2. **Tune parameters** if needed:
   - Chunk size (default: 1000)
   - Retrieved chunks (default: 5)
   - Temperature (default: 0.2)
3. **Add more documents** anytime - they'll be embedded and indexed automatically
4. **Deploy to production** when ready (see QUICK_START.md)

---

## 📚 Learn More:

For deep-dive on RAG concepts, see:
```
/root/.claude/skills/rag-chatbot/SKILL.md
```

This covers:
- Document chunking strategies
- Embedding & indexing
- Retrieval patterns (semantic, hybrid, filtered)
- Answer generation with citations
- Relevance tuning

---

## ✨ You're All Set!

Everything is configured and ready to go:
- ✅ Elasticsearch Cloud connected
- ✅ OpenAI API key configured
- ✅ Python code ready
- ✅ .env file complete

**Just run: `python dhammanagajjuna_chatbot_configured.py`**

Questions? Check QUICK_START.md for detailed explanations.

Happy building! 🚀

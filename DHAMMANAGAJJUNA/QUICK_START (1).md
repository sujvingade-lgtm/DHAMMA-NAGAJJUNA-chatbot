# Dhammanagajjuna Chatbot - Quick Start Guide

Your Elasticsearch Cloud is ready! Here's how to launch your chatbot in **5 minutes**.

## Step 1: Get OpenAI API Key (2 minutes)

1. Go to: https://platform.openai.com/api-keys
2. Sign up/login with your email
3. Click **"Create new secret key"**
4. Copy the key (looks like: `sk-...`)
5. Paste it into your `.env` file:
   ```
   OPENAI_API_KEY=sk-your-key-here
   ```

## Step 2: Prepare Your Files

```bash
# Create a folder for your documents
mkdir -p sample_data

# Place your dhammanagajjuna documents here:
# - .txt files (plain text)
# - .pdf files (PDFs)
# - .md files (markdown)

# Example:
# sample_data/dhammanagajjuna_teachings.txt
# sample_data/philosophy.pdf
# sample_data/practices.md
```

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 4: Configure Environment

```bash
# Copy the configured .env file
cp .env_configured .env

# Edit .env and add your OpenAI API key
nano .env  # or use your favorite editor
```

## Step 5: Run the Chatbot!

```bash
python dhammanagajjuna_chatbot_configured.py
```

You should see:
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

4️⃣  Starting Flask API...

============================================================
✅ READY! Chatbot running at http://localhost:5000
============================================================
```

## Step 6: Test It!

In **another terminal**, run:

```bash
# Test health check
curl http://localhost:5000/health

# Ask a question
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "What is the core philosophy of Dhammanagajjuna?"}'
```

Or use the Python test client:

```bash
python test_chatbot.py
```

## What Just Happened?

1. **Your documents** were split into overlapping chunks (1000 chars each)
2. **Each chunk** was converted to a vector using OpenAI embeddings
3. **All chunks** were indexed in your Elasticsearch Cloud
4. **Flask API** started listening on port 5000
5. **When you asked a question:**
   - Your question was embedded
   - Top-5 most similar chunks were retrieved (hybrid search)
   - Those chunks were passed to GPT
   - GPT generated a grounded answer with citations

## API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/chat` | POST | Ask the chatbot a question |
| `/health` | GET | Health check |
| `/stats` | GET | Index statistics |

### Example: POST /chat

```bash
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{
    "question": "What are the key practices of Dhammanagajjuna?"
  }'
```

**Response:**
```json
{
  "question": "What are the key practices of Dhammanagajjuna?",
  "answer": "Based on your teachings [1][2], the key practices include: ...",
  "sources": [
    {
      "title": "teachings",
      "url": "sample_data/teachings.txt",
      "score": 8.94
    },
    {
      "title": "practices",
      "url": "sample_data/practices.md",
      "score": 8.23
    }
  ],
  "conversation_turn": 1
}
```

## Troubleshooting

### "OPENAI_API_KEY not set"
→ Add your key to `.env` file

### "Connection failed to Elasticsearch"
→ Verify Cloud ID and API Key in `.env`
→ Check if Elasticsearch Cloud deployment is running

### "No document files found"
→ Place your `.txt` or `.pdf` files in `sample_data/` folder

### "Slow embedding"
→ Normal! First run embeds all chunks using OpenAI
→ Subsequent runs will be faster

## Customization

### Change chunk size (default: 1000)
Edit `dhammanagajjuna_chatbot_configured.py`, line ~180:
```python
chunks = chunk_documents(file_paths, chunk_size=1500, chunk_overlap=300)
```

### Change number of retrieved chunks (default: 5)
Edit line ~220:
```python
context_chunks = retrieve_context(es, question, k=10)  # Get top 10 instead
```

### Use a different LLM model
Edit `.env`:
```
LLM_MODEL=gpt-4o  # Higher quality, more expensive
```

## Production Deployment

For production (not local testing):

1. **Use Gunicorn instead of Flask debug:**
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 dhammanagajjuna_chatbot_configured:app
   ```

2. **Add authentication:**
   - Use API keys in request headers
   - Implement rate limiting

3. **Scale up Elasticsearch:**
   - Increase replicas in Elastic Cloud console
   - Monitor index size and performance

4. **Monitor & Log:**
   - Add structured logging
   - Track answer quality metrics
   - Monitor token usage

## Next Steps

✅ You have Elasticsearch Cloud running  
✅ You have the chatbot code  
✅ You need to add your OpenAI API key  

**Then:**
1. Add your documents to `sample_data/`
2. Run the chatbot
3. Ask questions!

Need help? Check `/root/.claude/skills/rag-chatbot/SKILL.md` for detailed RAG concepts.

Happy building! 🚀

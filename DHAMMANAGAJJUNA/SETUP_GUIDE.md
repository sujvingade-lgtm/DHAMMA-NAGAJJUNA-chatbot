# Dhammanagajjuna RAG Chatbot - Setup Guide

This guide helps you build a RAG (Retrieval-Augmented Generation) chatbot that answers questions grounded in your dhammanagajjuna knowledge base.

## Quick Start (5 steps)

### Step 1: Get Elasticsearch

**Option A: Elastic Cloud (Easiest)**
- Sign up free: https://www.elastic.co/cloud
- Create a deployment
- Copy `Cloud ID` and `API Key`

**Option B: Docker (Local)**
```bash
docker run -d --name elasticsearch \
  -e "xpack.security.enabled=false" \
  -p 9200:9200 \
  docker.elastic.co/elasticsearch/elasticsearch:latest
```

### Step 2: Get API Keys

Get an OpenAI API key: https://platform.openai.com/api-keys
- Free tier available with $5 credit
- Default model: `gpt-4o-mini` (cheap & good)

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment

Copy `.env.example` to `.env` and fill in:
```bash
cp .env.example .env
```

Edit `.env` with your credentials:
```
ELASTICSEARCH_CLOUD_ID=your-cloud-id
ELASTICSEARCH_API_KEY=your-api-key
OPENAI_API_KEY=your-openai-key
```

### Step 5: Prepare Your Documents

Create a `sample_data/` folder and add your dhammanagajjuna documents:
```bash
mkdir -p sample_data
# Place your .txt files here
cp my_teachings.txt sample_data/
```

### Step 6: Run the Chatbot

```bash
python dhammanagajjuna_chatbot.py
```

You should see:
```
✓ Connected to Elasticsearch Cloud
✓ Created index: dhammanagajjuna-knowledge
Processing: sample_data/dhammanagajjuna_teachings.txt
  ✓ Created 42 chunks
✓ Indexed 42 chunks, 0 failed

✓ Knowledge base ready with 42 chunks
🚀 Starting Flask server on http://localhost:5000
```

## Testing the Chatbot

In another terminal:
```bash
python test_chatbot.py
```

Or use curl:
```bash
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "What is the core philosophy?"}'
```

## How the RAG System Works

1. **Documents** → Split into chunks (500-1000 chars each)
2. **Embeddings** → Convert chunks to vectors using OpenAI embedding model
3. **Elasticsearch** → Store chunks + embeddings for fast retrieval
4. **Question** → Convert user question to embedding
5. **Retrieval** → Find top 5 most similar chunks (hybrid search: keyword + semantic)
6. **LLM** → Pass chunks + question to Claude/GPT
7. **Answer** → LLM generates grounded response with citations [1], [2], etc.

## Tuning Tips

### If the chatbot gives wrong answers:
- Increase `chunk_size` from 1000 to 1500 (more context per chunk)
- Increase `k` from 5 to 10 (retrieve more chunks)
- Check your documents have good content

### If answers are too vague:
- Decrease `chunk_size` to 500 (more precise passages)
- Lower `temperature` from 0.2 to 0.1 (more deterministic)

### If indexing is slow:
- Use smaller documents initially
- Batch process in chunks

## Architecture Reference

From the **rag-chatbot skill**, the RAG pipeline has 4 stages:

```
User Question
     ↓
   Embed
     ↓
Elasticsearch (kNN + keyword search)
     ↓
 Top-5 Chunks
     ↓
  LLM (GPT/Claude)
     ↓
 Grounded Answer + Sources
```

See `/root/.claude/skills/rag-chatbot/SKILL.md` for detailed implementation guide.

## File Structure

```
.
├── dhammanagajjuna_chatbot.py   # Main RAG chatbot app
├── test_chatbot.py               # Test client
├── requirements.txt              # Python dependencies
├── .env.example                  # Configuration template
├── SETUP_GUIDE.md               # This file
└── sample_data/                 # Your documents (create this)
    ├── teachings.txt
    ├── philosophy.txt
    └── ...
```

## Production Considerations

For production deployment:

1. **Authentication**: Add API key authentication to /chat endpoint
2. **Rate limiting**: Use Flask-Limiter to prevent abuse
3. **Logging**: Add structured logging for debugging
4. **Caching**: Cache frequently asked questions
5. **Monitoring**: Track answer quality metrics
6. **Scaling**: Use async workers (Gunicorn/uWSGI) instead of Flask debug mode

Example production run:
```bash
gunicorn -w 4 -b 0.0.0.0:5000 dhammanagajjuna_chatbot:app
```

## Troubleshooting

**"Connection refused" to Elasticsearch**
- Check Elasticsearch is running: `curl http://localhost:9200` (local) or verify Cloud ID
- Verify API key is correct in .env

**"No module named 'elasticsearch'"**
- Run: `pip install -r requirements.txt`

**Slow embedding/indexing**
- Normal for first time - embeddings are computed for each chunk
- For 1000s of documents, consider batch processing

**Poor answer quality**
- Add more/better documents to knowledge base
- Adjust chunking strategy (see rag-chatbot skill SKILL.md section 3)
- Try different embedding model (text-embedding-3-large)

## Next Steps

1. ✅ Set up Elasticsearch
2. ✅ Get API keys
3. ✅ Add your dhammanagajjuna documents
4. ✅ Run the chatbot
5. → Try different chunk sizes and retrieve counts
6. → Build a web UI (React/Vue) to make it user-friendly
7. → Add multi-turn conversation with memory
8. → Deploy to production (Heroku, AWS, etc.)

## More Resources

- **RAG Skill**: `/root/.claude/skills/rag-chatbot/SKILL.md`
- **Elasticsearch Docs**: https://www.elastic.co/docs
- **OpenAI Embeddings**: https://platform.openai.com/docs/guides/embeddings
- **LangChain**: https://python.langchain.com

Happy building! 🚀

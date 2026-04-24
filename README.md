# 💰 LLM-Powered Financial Assistant

> An AI-powered conversational assistant for **Cards & Payments**, **Financial Compliance**, and **Fraud Detection** — built using **OpenAI GPT-4**, **LLAMA 2**, **LangChain**, and **RAG (Retrieval-Augmented Generation)**.

---

## 🖼️ Preview

```
═══════════════════════════════════════════════════════════════
   💰 LLM-POWERED FINANCIAL ASSISTANT
   Cards & Payments | Compliance | Fraud Detection
   Powered by: OpenAI GPT-4 + LangChain + RAG
═══════════════════════════════════════════════════════════════

🧑 You: What is the dispute resolution timeframe for credit card fraud?

🤖 Assistant: Under Regulation Z, the issuing bank must acknowledge a 
dispute within 5 business days and resolve it within 45 days (or 90 days 
for point-of-sale transactions). The cardholder must report unauthorized 
charges within 60 days of the statement date...

📚 Knowledge Sources: Credit Card Dispute Resolution Policy
⏰ 2025-01-20 14:32:10
```

---

## 📌 Project Description

This project demonstrates how **Large Language Models (LLMs)** can be applied to real-world **financial services** use cases. It combines:

- **OpenAI GPT-4 / GPT-3.5** for intelligent conversational responses
- **LLAMA 2** concepts for on-premise, privacy-preserving deployment
- **LangChain** for building the conversational AI pipeline
- **RAG (Retrieval-Augmented Generation)** to ground responses in verified financial documents
- **FAISS** vector store for fast semantic search over knowledge base

---

## ✨ Features

| Feature | Details |
|---|---|
| 🧠 LLM Integration | OpenAI GPT-4 / GPT-3.5-turbo via LangChain |
| 📚 RAG Pipeline | FAISS vector store with financial knowledge base |
| 💬 Conversational Memory | Multi-turn conversation with context retention |
| 🔧 Prompt Engineering | Domain-specific system prompts for financial accuracy |
| 📋 Source Citations | Every answer cites the knowledge base source |
| 💾 Conversation Logging | Save chat history to JSON |
| 🟡 Demo Mode | Test without API key using `demo.py` |
| 🔒 Secure Config | API keys via `.env` file (never hardcoded) |

---

## 🏦 Knowledge Base Topics

The assistant has expertise in:

- ✅ **Credit Card Dispute Resolution** (Regulation Z, Regulation E)
- ✅ **PCI DSS Compliance** (v4.0 requirements)
- ✅ **AML / KYC** (Anti-Money Laundering, Know Your Customer)
- ✅ **Card Payment Processing Flow** (Authorization, Settlement)
- ✅ **Fraud Detection** (CNP fraud, 3DS2, EMV, Tokenization)
- ✅ **RBI Guidelines** (UPI, Digital Payments, Data Localization)
- ✅ **LLAMA 2 in Finance** (On-premise LLM deployment)

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| **Python 3.9+** | Core language |
| **OpenAI GPT-4** | Primary LLM for responses |
| **LLAMA 2** | On-premise alternative LLM |
| **LangChain** | LLM orchestration framework |
| **FAISS** | Vector similarity search (RAG) |
| **OpenAI Embeddings** | Text vectorization for RAG |
| **python-dotenv** | Secure API key management |

---

## 🚀 How to Run

### Option A: Demo Mode (No API Key Required) ✅

Perfect for testing and understanding the project:

```bash
# 1. Clone the repository
git clone https://github.com/Theadityaraj05/llm-financial-assistant.git
cd llm-financial-assistant

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the demo
python demo.py
```

---

### Option B: Full GPT-4 Mode (Requires OpenAI API Key)

```bash
# 1. Clone the repository
git clone https://github.com/Theadityaraj05/llm-financial-assistant.git
cd llm-financial-assistant

# 2. Create virtual environment (recommended)
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up API key
cp .env.example .env
# Edit .env and add your OpenAI API key

# 5. Run the full assistant
python financial_assistant.py
```

### Get Your OpenAI API Key
1. Go to [platform.openai.com/api-keys](https://platform.openai.com/api-keys)
2. Create a new secret key
3. Copy it into your `.env` file

---

## 📁 Project Structure

```
llm-financial-assistant/
│
├── financial_assistant.py    # Main GPT-4 + RAG powered assistant
├── demo.py                   # Demo mode (no API key needed)
├── requirements.txt          # Python dependencies
├── .env.example              # Environment variables template
├── .gitignore                # Git ignore rules
└── README.md                 # This file
```

---

## 💬 Sample Questions to Ask

```
• What is the dispute resolution timeframe for credit card fraud?
• Explain PCI DSS compliance requirements for card data storage.
• What are the red flags for money laundering in payments?
• How does the card payment authorization flow work?
• What is 3D Secure 2.0 and how does it prevent online fraud?
• What are RBI guidelines for UPI transactions in India?
• How can LLAMA 2 be deployed in financial compliance use cases?
```

---

## 🔧 How RAG Works in This Project

```
User Question
     │
     ▼
┌─────────────────┐
│  Text Embedding │  ← Convert question to vector
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  FAISS Search   │  ← Find most relevant financial docs
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Context + Q    │  ← Combine docs + question into prompt
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   GPT-4 / LLM   │  ← Generate grounded, accurate answer
└────────┬────────┘
         │
         ▼
   Answer + Sources
```

---

## 📊 Sample Output

```
🧑 You: What are the key PCI DSS requirements?

🤖 Assistant: PCI DSS v4.0 outlines 12 core requirements for protecting 
cardholder data:

1. Install and maintain network security controls
2. Apply secure configurations to all system components  
3. Protect stored account data with AES-256 encryption
4. Use strong cryptography during data transmission
5. Protect systems against malware
...

Non-compliance can result in fines ranging from $5,000 to $100,000 per month.

📚 Knowledge Sources: PCI DSS Compliance Requirements
⏰ 2025-01-20 14:35:22
```

---

## 🔒 Security Note

> ⚠️ **Never commit your `.env` file or API keys to GitHub!**  
> The `.gitignore` file already excludes `.env` from commits.  
> Always use `.env.example` as a template.

---

## 💡 Possible Improvements

| Improvement | Library | Difficulty |
|---|---|---|
| LLAMA 2 local deployment | `llama-cpp-python` | ⭐⭐⭐ |
| Streamlit web UI | `streamlit` | ⭐⭐ |
| PDF document ingestion | `pypdf` | ⭐⭐ |
| Multi-language support | LangChain + Translation | ⭐⭐⭐ |
| Fine-tuning on financial data | OpenAI Fine-tuning API | ⭐⭐⭐ |
| Voice input/output | `whisper` + `TTS` | ⭐⭐⭐ |

---

## ⚠️ Disclaimer

> This project is for **educational and portfolio purposes only**.  
> The financial information provided is for learning about AI applications.  
> **Do not use this for actual financial or legal advice.**

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

## 🙋‍♂️ Author

**Aditya Raj**  
AI Developer | ML Engineer  
📧 rajaditya02520@gmail.com  
🔗 [LinkedIn](https://linkedin.com/in/aditya-raj-ai11)  
🐙 [GitHub](https://github.com/Theadityaraj05)

---

⭐ If you found this helpful, please **star the repo** and feel free to **fork and contribute**!

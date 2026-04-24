"""
╔══════════════════════════════════════════════════════════════╗
║       LLM-Powered Financial Assistant                        ║
║       Using OpenAI GPT-4 + LLAMA 2 + LangChain + RAG        ║
║       Author: Aditya Raj                                     ║
║       Domain: Cards & Payments / Financial Compliance        ║
╚══════════════════════════════════════════════════════════════╝
"""

import os
import json
import time
from datetime import datetime
from dotenv import load_dotenv

# LangChain imports
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from langchain_community.vectorstores import FAISS
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document
from langchain.prompts import PromptTemplate, ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate

# Load environment variables
load_dotenv()

# ──────────────────────────────────────────────
# CONFIGURATION
# ──────────────────────────────────────────────
CONFIG = {
    "model":         "gpt-4",          # Change to "gpt-3.5-turbo" if needed
    "temperature":   0.2,              # Low = more factual, High = more creative
    "max_tokens":    1024,
    "chunk_size":    500,
    "chunk_overlap": 50,
}

# ──────────────────────────────────────────────
# FINANCIAL KNOWLEDGE BASE (RAG Documents)
# These simulate real compliance & payment docs
# ──────────────────────────────────────────────
FINANCIAL_KNOWLEDGE_BASE = [
    {
        "title": "Credit Card Dispute Resolution Policy",
        "content": """
        Credit card dispute resolution follows a structured process under Regulation E and Regulation Z.
        When a cardholder reports an unauthorized transaction, the bank must acknowledge within 5 business days
        and resolve within 45 days (90 days for POS transactions). The cardholder must report fraud within
        60 days of the statement date. During investigation, provisional credit may be issued. If the dispute
        is resolved in favor of the merchant, the provisional credit is reversed with 5 days notice.
        Common dispute reasons include: unauthorized charges, merchandise not received, duplicate billing,
        credit not processed, and subscription cancellations. The chargeback process involves the issuing bank,
        card network (Visa/Mastercard), and acquiring bank.
        """
    },
    {
        "title": "PCI DSS Compliance Requirements",
        "content": """
        PCI DSS (Payment Card Industry Data Security Standard) version 4.0 requires organizations to:
        1. Install and maintain network security controls
        2. Apply secure configurations to all system components
        3. Protect stored account data with encryption (AES-256 recommended)
        4. Protect cardholder data with strong cryptography during transmission
        5. Protect all systems against malware with regular updates
        6. Develop and maintain secure systems and software
        7. Restrict access to cardholder data by business need
        8. Identify users and authenticate access to system components
        9. Restrict physical access to cardholder data
        10. Log and monitor all access to network resources and cardholder data
        11. Test security systems and processes regularly
        12. Support information security with organizational policies
        Non-compliance can result in fines of $5,000 to $100,000 per month.
        """
    },
    {
        "title": "AML (Anti-Money Laundering) in Payments",
        "content": """
        Anti-Money Laundering regulations require financial institutions to implement KYC (Know Your Customer)
        procedures. Suspicious Activity Reports (SARs) must be filed within 30 days of detecting suspicious
        activity. Red flags include: structuring transactions below $10,000 threshold, rapid movement of funds,
        transactions inconsistent with customer profile, and high-risk geography transactions.
        The three stages of money laundering are placement, layering, and integration.
        Under BSA (Bank Secrecy Act), Currency Transaction Reports (CTRs) are required for cash transactions
        exceeding $10,000. Customer Due Diligence (CDD) requires verifying identity, understanding the nature
        of customer relationships, and ongoing monitoring of transactions.
        """
    },
    {
        "title": "Card Payment Processing Flow",
        "content": """
        The card payment processing flow involves 5 key parties:
        1. Cardholder - initiates the transaction
        2. Merchant - accepts the payment
        3. Acquiring Bank - merchant's bank that processes transactions
        4. Card Network - Visa, Mastercard, Amex, or RuPay routing the transaction
        5. Issuing Bank - cardholder's bank that approves/declines
        
        Authorization flow: Cardholder swipes/taps → Merchant POS sends to Acquirer → Acquirer routes
        through Network → Network forwards to Issuer → Issuer approves/declines → Response sent back.
        Settlement occurs within T+1 or T+2 business days. Interchange fees are paid by the acquiring bank
        to the issuing bank, typically 1.5-3.5% of transaction value. Scheme fees are paid to the card network.
        MDR (Merchant Discount Rate) is the total fee charged to the merchant.
        """
    },
    {
        "title": "Fraud Detection in Card Payments",
        "content": """
        Modern fraud detection uses machine learning models to analyze transaction patterns in real time.
        Key fraud indicators include: velocity checks (multiple transactions in short time), geographic anomalies
        (transaction far from home location), unusual merchant category codes, transactions at odd hours,
        and amounts just below round numbers. 
        CNP (Card Not Present) fraud is the most common type in e-commerce.
        3D Secure 2.0 (3DS2) adds authentication layer for online transactions using biometrics or OTP.
        Tokenization replaces card numbers with tokens for secure storage. EMV chips generate unique
        transaction codes making card cloning difficult. Real-time fraud scoring uses neural networks
        and gradient boosting models. False positive rate must be balanced with fraud detection rate
        to avoid customer friction.
        """
    },
    {
        "title": "RBI Guidelines for Digital Payments in India",
        "content": """
        The Reserve Bank of India (RBI) mandates several requirements for digital payments:
        Two-Factor Authentication (2FA) is mandatory for all card-not-present transactions.
        UPI (Unified Payments Interface) is governed by NPCI under RBI oversight.
        Prepaid Payment Instruments (PPIs) require full KYC for wallets above Rs. 10,000 monthly limit.
        Recurring payments require e-mandate registration and notification 24 hours before debit.
        International transactions require additional factor authentication.
        RuPay is the domestic card scheme promoted by NPCI. Data localization mandates all payment
        data of Indian users to be stored within India. Tokenization of card data is mandatory for
        all card-on-file transactions as per RBI circular dated September 2021.
        """
    },
    {
        "title": "LLAMA 2 and Open Source LLM Usage in Finance",
        "content": """
        LLAMA 2 (Large Language Model Meta AI) is an open-source LLM that can be deployed on-premise,
        making it suitable for financial institutions with strict data privacy requirements.
        Unlike OpenAI GPT models, LLAMA 2 can be fine-tuned on proprietary financial data without
        sending data to external APIs. Common use cases include: internal document Q&A, compliance
        checking, transaction narrative generation, and customer service automation.
        LLAMA 2 comes in 7B, 13B, and 70B parameter versions. For financial applications, the 13B
        model with fine-tuning offers good balance of performance and resource usage.
        Retrieval Augmented Generation (RAG) with LLAMA 2 allows grounding responses in verified
        financial documents, reducing hallucination risk critical in compliance contexts.
        """
    }
]

# ──────────────────────────────────────────────
# SYSTEM PROMPT (Prompt Engineering)
# ──────────────────────────────────────────────
SYSTEM_PROMPT = """You are a specialized Financial AI Assistant with deep expertise in:
- Cards & Payments processing (Visa, Mastercard, RuPay, UPI)
- Banking compliance and regulatory frameworks (PCI DSS, AML, RBI guidelines)
- Fraud detection and prevention strategies
- Financial risk analysis and management
- LLM applications in financial services

You provide accurate, professional, and compliance-aware responses.
Always cite relevant regulations or standards when applicable.
If a question is outside your financial domain expertise, clearly state that.
Never provide actual financial advice for investment decisions — only educational information.

Context from knowledge base:
{context}

Chat History:
{chat_history}
"""

# ──────────────────────────────────────────────
# CLASS: Financial Assistant
# ──────────────────────────────────────────────
class FinancialAssistant:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("❌ OPENAI_API_KEY not found! Please set it in your .env file.")
        
        print("\n🔧 Initializing Financial Assistant...")
        self.llm = self._init_llm()
        self.embeddings = self._init_embeddings()
        self.vectorstore = self._build_vectorstore()
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
            output_key="answer"
        )
        self.chain = self._build_chain()
        print("✅ Financial Assistant ready!\n")

    def _init_llm(self):
        """Initialize OpenAI GPT-4 LLM"""
        print(f"   Loading {CONFIG['model']}...")
        return ChatOpenAI(
            model=CONFIG["model"],
            temperature=CONFIG["temperature"],
            max_tokens=CONFIG["max_tokens"],
            api_key=self.api_key
        )

    def _init_embeddings(self):
        """Initialize OpenAI Embeddings for RAG"""
        print("   Setting up embeddings...")
        return OpenAIEmbeddings(api_key=self.api_key)

    def _build_vectorstore(self):
        """Build FAISS vector store from knowledge base (RAG)"""
        print("   Building knowledge base (RAG)...")
        
        # Convert knowledge base to LangChain Documents
        docs = []
        for item in FINANCIAL_KNOWLEDGE_BASE:
            doc = Document(
                page_content=item["content"],
                metadata={"title": item["title"]}
            )
            docs.append(doc)

        # Split documents into chunks
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=CONFIG["chunk_size"],
            chunk_overlap=CONFIG["chunk_overlap"]
        )
        chunks = splitter.split_documents(docs)

        # Create FAISS vector store
        vectorstore = FAISS.from_documents(chunks, self.embeddings)
        print(f"   ✅ Indexed {len(chunks)} knowledge chunks")
        return vectorstore

    def _build_chain(self):
        """Build Conversational RAG Chain"""
        print("   Building conversational chain...")

        # Custom prompt
        prompt = ChatPromptTemplate.from_messages([
            SystemMessagePromptTemplate.from_template(SYSTEM_PROMPT),
            HumanMessagePromptTemplate.from_template("{question}")
        ])

        chain = ConversationalRetrievalChain.from_llm(
            llm=self.llm,
            retriever=self.vectorstore.as_retriever(search_kwargs={"k": 3}),
            memory=self.memory,
            return_source_documents=True,
            combine_docs_chain_kwargs={"prompt": prompt}
        )
        return chain

    def ask(self, question: str) -> dict:
        """Ask a question and get an answer with sources"""
        try:
            response = self.chain.invoke({"question": question})
            sources = list(set([
                doc.metadata.get("title", "Unknown")
                for doc in response.get("source_documents", [])
            ]))
            return {
                "answer": response["answer"],
                "sources": sources,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
        except Exception as e:
            return {
                "answer": f"Error: {str(e)}",
                "sources": [],
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }

    def save_conversation(self, history: list, filename: str = "conversation_log.json"):
        """Save conversation history to JSON"""
        with open(filename, "w") as f:
            json.dump(history, f, indent=2)
        print(f"\n💾 Conversation saved to {filename}")

# ──────────────────────────────────────────────
# DEMO QUESTIONS (for testing)
# ──────────────────────────────────────────────
DEMO_QUESTIONS = [
    "What is the dispute resolution timeframe for credit card fraud under Regulation Z?",
    "Explain PCI DSS compliance requirements for storing card data.",
    "What are the red flags for money laundering in payment transactions?",
    "How does the card payment authorization flow work?",
    "What is 3D Secure 2.0 and how does it prevent CNP fraud?",
    "What are RBI guidelines for UPI and digital payments in India?",
    "How can LLAMA 2 be used in financial compliance applications?",
]

# ──────────────────────────────────────────────
# MAIN: Interactive Chat Loop
# ──────────────────────────────────────────────
def main():
    print("=" * 65)
    print("   💰 LLM-POWERED FINANCIAL ASSISTANT")
    print("   Cards & Payments | Compliance | Fraud Detection")
    print("   Powered by: OpenAI GPT-4 + LangChain + RAG")
    print("=" * 65)

    # Initialize assistant
    try:
        assistant = FinancialAssistant()
    except ValueError as e:
        print(e)
        return

    conversation_history = []

    print("📌 Commands:")
    print("  • Type your question and press Enter")
    print("  • Type 'demo' to run demo questions")
    print("  • Type 'save' to save conversation")
    print("  • Type 'clear' to clear history")
    print("  • Type 'quit' to exit")
    print("-" * 65)

    while True:
        try:
            user_input = input("\n🧑 You: ").strip()

            if not user_input:
                continue

            elif user_input.lower() == 'quit':
                print("\n👋 Goodbye! Thank you for using Financial Assistant.")
                break

            elif user_input.lower() == 'demo':
                print("\n🎯 Running Demo Questions...\n")
                for i, question in enumerate(DEMO_QUESTIONS[:3], 1):
                    print(f"❓ Demo Q{i}: {question}")
                    result = assistant.ask(question)
                    print(f"🤖 Answer: {result['answer'][:300]}...")
                    print(f"📚 Sources: {', '.join(result['sources'])}")
                    print("-" * 50)
                    time.sleep(1)
                continue

            elif user_input.lower() == 'save':
                assistant.save_conversation(conversation_history)
                continue

            elif user_input.lower() == 'clear':
                assistant.memory.clear()
                conversation_history = []
                print("🧹 Conversation history cleared.")
                continue

            # Get answer
            print("\n🤖 Assistant: Thinking...", end="\r")
            result = assistant.ask(user_input)

            print(f"\n🤖 Assistant: {result['answer']}")
            print(f"\n📚 Knowledge Sources: {', '.join(result['sources']) if result['sources'] else 'General knowledge'}")
            print(f"⏰ {result['timestamp']}")

            # Save to history
            conversation_history.append({
                "question": user_input,
                "answer": result["answer"],
                "sources": result["sources"],
                "timestamp": result["timestamp"]
            })

        except KeyboardInterrupt:
            print("\n\n👋 Session interrupted. Goodbye!")
            break

if __name__ == "__main__":
    main()

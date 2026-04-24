"""
╔══════════════════════════════════════════════════════════════╗
║   LLM Financial Assistant - DEMO (No API Key Required)       ║
║   This demo simulates the assistant's behavior locally       ║
║   Perfect for testing before setting up OpenAI API key       ║
╚══════════════════════════════════════════════════════════════╝
"""

import json
import time
from datetime import datetime

# ── Simulated Knowledge Base ──
KNOWLEDGE_BASE = {
    "dispute": """
    Under Regulation Z, credit card dispute resolution requires:
    • Bank must acknowledge within 5 business days
    • Must resolve within 45 days (90 days for POS transactions)
    • Cardholder must report fraud within 60 days of statement
    • Provisional credit may be issued during investigation
    Source: Credit Card Dispute Resolution Policy
    """,
    "pci": """
    PCI DSS v4.0 Key Requirements:
    • Encrypt stored card data using AES-256
    • Restrict access by business need
    • Log all access to cardholder data
    • Conduct regular penetration testing
    • Non-compliance fines: $5,000 - $100,000/month
    Source: PCI DSS Compliance Requirements
    """,
    "fraud": """
    Fraud Detection Red Flags:
    • Velocity checks: multiple transactions in short time
    • Geographic anomalies: transaction far from home
    • Unusual merchant category codes
    • CNP (Card Not Present) fraud is most common in e-commerce
    • 3DS2 adds biometric/OTP authentication
    • EMV chips generate unique transaction codes
    Source: Fraud Detection in Card Payments
    """,
    "aml": """
    AML (Anti-Money Laundering) Key Points:
    • SARs must be filed within 30 days of suspicious activity
    • CTRs required for cash transactions exceeding $10,000
    • Three stages: Placement → Layering → Integration
    • KYC: verify identity, understand customer relationships
    • Red flags: structuring below $10k, rapid fund movement
    Source: AML in Payments
    """,
    "payment flow": """
    Card Payment Processing Flow:
    1. Cardholder swipes/taps at merchant POS
    2. Merchant POS → Acquiring Bank
    3. Acquiring Bank → Card Network (Visa/Mastercard/RuPay)
    4. Card Network → Issuing Bank
    5. Issuing Bank → Approves/Declines
    6. Response travels back same path
    Settlement: T+1 or T+2 business days
    MDR (Merchant Discount Rate): 1.5-3.5%
    Source: Card Payment Processing Flow
    """,
    "rbi": """
    RBI Guidelines for Digital Payments:
    • 2FA mandatory for all card-not-present transactions
    • UPI governed by NPCI under RBI oversight
    • PPI wallets: full KYC for >Rs.10,000 monthly limit
    • Recurring payments: notification 24 hours before debit
    • Card data tokenization mandatory for card-on-file
    • Data localization: payment data must stay in India
    Source: RBI Guidelines for Digital Payments
    """,
    "llama": """
    LLAMA 2 in Financial Services:
    • Open-source LLM deployable on-premise for data privacy
    • Available in 7B, 13B, and 70B parameter versions
    • Can be fine-tuned on proprietary financial data
    • RAG integration reduces hallucination in compliance
    • Use cases: document Q&A, compliance checking, customer service
    • 13B model recommended for financial applications
    Source: LLAMA 2 and Open Source LLM Usage in Finance
    """
}

DEMO_QA = [
    {
        "q": "What is the timeframe for credit card dispute resolution?",
        "keywords": ["dispute", "fraud", "charge"],
        "key": "dispute"
    },
    {
        "q": "Explain PCI DSS compliance for card data storage.",
        "keywords": ["pci", "compliance", "encrypt", "store"],
        "key": "pci"
    },
    {
        "q": "What are fraud detection red flags in payments?",
        "keywords": ["fraud", "detect", "suspicious", "unauthorized"],
        "key": "fraud"
    },
    {
        "q": "How does money laundering work in payment systems?",
        "keywords": ["aml", "money laundering", "sar", "kyc", "suspicious"],
        "key": "aml"
    },
    {
        "q": "Explain the card payment authorization flow.",
        "keywords": ["payment", "flow", "authorization", "process", "visa", "mastercard"],
        "key": "payment flow"
    },
    {
        "q": "What are RBI guidelines for UPI transactions?",
        "keywords": ["rbi", "upi", "india", "digital", "rbi"],
        "key": "rbi"
    },
    {
        "q": "How is LLAMA 2 used in financial compliance?",
        "keywords": ["llama", "open source", "llm", "fine-tune"],
        "key": "llama"
    },
]


def get_answer(question: str) -> dict:
    """Simple keyword-based answer retrieval (simulates RAG)"""
    q_lower = question.lower()
    
    for item in DEMO_QA:
        if any(kw in q_lower for kw in item["keywords"]):
            answer = KNOWLEDGE_BASE[item["key"]].strip()
            return {
                "answer": answer,
                "source": f"Financial Knowledge Base - {item['key'].title()}",
                "model": "Demo Mode (Simulated RAG)",
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
    
    return {
        "answer": (
            "I don't have specific information on that topic in demo mode.\n"
            "Try asking about: dispute resolution, PCI DSS, fraud detection,\n"
            "AML/KYC, payment flow, RBI guidelines, or LLAMA 2 in finance."
        ),
        "source": "N/A",
        "model": "Demo Mode",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }


def run_auto_demo():
    """Run automatic demo with all sample questions"""
    print("\n" + "=" * 65)
    print("   🎯 RUNNING AUTOMATIC DEMO")
    print("=" * 65)
    
    results = []
    for i, item in enumerate(DEMO_QA, 1):
        print(f"\n❓ Q{i}: {item['q']}")
        time.sleep(0.5)
        result = get_answer(item["q"])
        print(f"🤖 Answer:\n{result['answer']}")
        print(f"📚 Source: {result['source']}")
        print(f"⏰ {result['timestamp']}")
        print("-" * 50)
        results.append({"question": item["q"], **result})
        time.sleep(0.3)
    
    # Save demo results
    with open("demo_results.json", "w") as f:
        json.dump(results, f, indent=2)
    print("\n💾 Demo results saved to demo_results.json")


def interactive_demo():
    """Interactive demo chat"""
    print("\n" + "=" * 65)
    print("   💬 INTERACTIVE DEMO MODE")
    print("   (Type questions about Cards, Payments, Compliance)")
    print("=" * 65)
    print("\n📌 Try asking about:")
    print("   • Credit card dispute resolution")
    print("   • PCI DSS compliance")
    print("   • Fraud detection")
    print("   • AML / KYC")
    print("   • Card payment flow")
    print("   • RBI / UPI guidelines")
    print("   • LLAMA 2 in finance")
    print("\n   Type 'quit' to exit | 'auto' for automatic demo")
    print("-" * 65)

    history = []
    while True:
        try:
            user_input = input("\n🧑 You: ").strip()
            if not user_input:
                continue
            elif user_input.lower() == 'quit':
                print("\n👋 Thank you for using the Financial Assistant Demo!")
                if history:
                    with open("conversation_log.json", "w") as f:
                        json.dump(history, f, indent=2)
                    print("💾 Conversation saved to conversation_log.json")
                break
            elif user_input.lower() == 'auto':
                run_auto_demo()
                continue

            result = get_answer(user_input)
            print(f"\n🤖 Assistant:\n{result['answer']}")
            print(f"\n📚 Source: {result['source']}")
            print(f"🧠 Model: {result['model']}")
            print(f"⏰ {result['timestamp']}")
            
            history.append({"question": user_input, **result})

        except KeyboardInterrupt:
            print("\n\n👋 Session ended.")
            break


def main():
    print("=" * 65)
    print("   💰 LLM-POWERED FINANCIAL ASSISTANT")
    print("   Cards & Payments | Compliance | Fraud | AML")
    print("   🟡 DEMO MODE - No API Key Required")
    print("=" * 65)
    print("\nThis demo simulates the full assistant locally.")
    print("For the real GPT-4 powered version, run: python financial_assistant.py")
    print("(Requires OpenAI API key in .env file)\n")

    print("Choose mode:")
    print("  1. Interactive Demo (chat with the assistant)")
    print("  2. Auto Demo (run all sample questions automatically)")
    
    choice = input("\nEnter 1 or 2 (default: 1): ").strip()
    
    if choice == "2":
        run_auto_demo()
    else:
        interactive_demo()


if __name__ == "__main__":
    main()

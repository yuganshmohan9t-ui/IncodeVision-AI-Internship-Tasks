# ============================================================
#  AI CHATBOT — IncodevVision Internship Task 1
#  Author   : Yugansh Mohan
#  Platform : Python 3.8+ | Terminal / CLI
#  Version  : 1.0.0
# ============================================================

import time
import textwrap

# ─────────────────────────────────────────────
#  RESPONSE KNOWLEDGE BASE (Dictionary NLP Map)
# ─────────────────────────────────────────────

RESPONSES = {
    # ── GREETINGS ──────────────────────────────────────────
    ("hello", "hi", "hey", "good morning", "good afternoon",
     "good evening", "howdy", "greetings", "sup", "what's up"):
        "Hello! 👋 Welcome to FinBot. I'm your AI assistant specialised in "
        "finance, technology, and business queries. How can I help you today?",

    # ── BOT IDENTITY ───────────────────────────────────────
    ("who are you", "what are you", "what is your name",
     "tell me about yourself", "introduce yourself"):
        "I am FinBot — an AI-powered chatbot built by Yugansh Mohan as part of "
        "the IncodevVision AI Internship. I can answer queries related to finance, "
        "FinTech, business concepts, artificial intelligence, and general tech FAQs.",

    # ── CAPABILITIES ───────────────────────────────────────
    ("what can you do", "your features", "help", "commands",
     "capabilities", "what do you know"):
        ("I can assist you with the following topics:\n"
         "  [1] Finance & Investment concepts\n"
         "  [2] FinTech industry FAQs\n"
         "  [3] Artificial Intelligence basics\n"
         "  [4] Stock market terminology\n"
         "  [5] Business and startup queries\n"
         "  [6] Python programming questions\n"
         "Type any question and I will do my best to assist!"),

    # ── FINANCE: STOCK MARKET ──────────────────────────────
    ("what is a stock", "define stock", "stocks explained"):
        "A stock (also called a share or equity) represents a unit of ownership "
        "in a publicly listed company. When you buy a stock, you become a partial "
        "owner (shareholder) of that company and are entitled to a proportional "
        "share of its profits and assets. Stocks are traded on exchanges like the "
        "NSE (India), NYSE (USA), and LSE (UK).",

    ("what is pe ratio", "explain pe ratio", "price to earnings",
     "p/e ratio", "what is p/e"):
        "The Price-to-Earnings (P/E) Ratio is a valuation metric that tells you "
        "how much investors are paying per rupee/dollar of a company's earnings.\n\n"
        "  Formula: P/E = Market Price per Share ÷ Earnings per Share (EPS)\n\n"
        "A high P/E suggests the market expects strong future growth. A low P/E "
        "may indicate the stock is undervalued or facing headwinds. The average "
        "Nifty 50 P/E historically ranges between 18x–25x.",

    ("what is market cap", "market capitalisation", "explain market cap"):
        "Market Capitalisation (Market Cap) is the total market value of a company's "
        "outstanding shares.\n\n"
        "  Formula: Market Cap = Current Share Price × Total Shares Outstanding\n\n"
        "Classification:\n"
        "  • Large-cap : > ₹20,000 Crore  (e.g., Reliance, TCS, HDFC Bank)\n"
        "  • Mid-cap   : ₹5,000–20,000 Cr  (e.g., Mphasis, Persistent)\n"
        "  • Small-cap : < ₹5,000 Crore",

    ("what is dividend", "explain dividend", "dividend yield"):
        "A dividend is a portion of a company's profits distributed to shareholders, "
        "typically on a quarterly or annual basis.\n\n"
        "  Dividend Yield = (Annual Dividend per Share ÷ Current Stock Price) × 100\n\n"
        "Example: If a stock trades at ₹500 and pays ₹10/share annually, "
        "the dividend yield is 2.0%. High dividend stocks are favoured by "
        "income-seeking investors.",

    ("what is nifty", "nifty 50", "explain nifty"):
        "The Nifty 50 is the flagship benchmark index of the National Stock Exchange "
        "(NSE) of India. It tracks the performance of the top 50 large-cap companies "
        "listed on NSE, representing approximately 13 sectors of the Indian economy. "
        "It is managed by NSE Indices Ltd and serves as a barometer of Indian equity "
        "market health.",

    ("what is sensex", "bse sensex", "explain sensex"):
        "The BSE Sensex (Sensitive Index) is the benchmark equity index of the Bombay "
        "Stock Exchange (BSE). It tracks 30 well-established, financially sound "
        "companies across key sectors. Like Nifty 50, it reflects the overall "
        "performance of the Indian stock market and is one of the oldest indices "
        "in Asia, established in 1986.",

    # ── FINANCE: INVESTMENT ────────────────────────────────
    ("what is sip", "systematic investment plan", "explain sip"):
        "A Systematic Investment Plan (SIP) allows you to invest a fixed amount "
        "in mutual funds at regular intervals (weekly/monthly). Key benefits:\n"
        "  • Rupee Cost Averaging — buys more units when price is low\n"
        "  • Power of Compounding — wealth grows exponentially over time\n"
        "  • Disciplined investing — removes emotional decision-making\n"
        "  • Start with as little as ₹500/month\n"
        "SIP is ideal for long-term wealth creation (5–20 years).",

    ("what is mutual fund", "mutual funds explained", "define mutual fund"):
        "A mutual fund is a professionally managed investment vehicle that pools "
        "money from multiple investors to purchase a diversified portfolio of "
        "securities (equities, bonds, money market instruments). Managed by a "
        "SEBI-registered Asset Management Company (AMC), it offers retail investors "
        "access to diversification and expert portfolio management.",

    ("what is etf", "exchange traded fund", "explain etf"):
        "An Exchange-Traded Fund (ETF) is an investment fund traded on stock "
        "exchanges, similar to individual stocks. It tracks an index, commodity, "
        "or basket of assets. Key features:\n"
        "  • Lower expense ratio than active mutual funds\n"
        "  • Real-time pricing and high liquidity\n"
        "  • Diversification in a single instrument\n"
        "Examples: Nifty 50 BeES, Nippon India ETF Gold, Mirae Nasdaq 100.",

    # ── FINTECH ────────────────────────────────────────────
    ("what is fintech", "define fintech", "explain fintech"):
        "FinTech (Financial Technology) refers to the integration of technology "
        "into financial services to improve efficiency, accessibility, and user "
        "experience. Key sectors include:\n"
        "  • Digital Payments (PhonePe, GPay, Paytm)\n"
        "  • Neobanking (Jupiter, Fi, Niyo)\n"
        "  • Robo-Advisory & WealthTech (Zerodha, Groww)\n"
        "  • InsurTech (Acko, Digit)\n"
        "  • RegTech, LendingTech, Blockchain/DeFi\n"
        "FinTech is one of the fastest-growing sectors globally.",

    ("what is upi", "upi payment", "unified payments interface"):
        "UPI (Unified Payments Interface) is a real-time payment system developed "
        "by the National Payments Corporation of India (NPCI) that enables instant "
        "fund transfers between bank accounts using a smartphone. It processes over "
        "12 billion transactions monthly (2026), making India the global leader in "
        "real-time payments by volume.",

    ("what is blockchain", "blockchain explained", "define blockchain"):
        "Blockchain is a distributed, immutable, decentralised ledger technology "
        "that records transactions across a network of computers (nodes). Each "
        "'block' contains a set of transaction records and is cryptographically "
        "linked to the previous block, forming a tamper-proof 'chain'. It is the "
        "foundational technology behind Bitcoin, Ethereum, and smart contracts.",

    # ── ARTIFICIAL INTELLIGENCE ────────────────────────────
    ("what is ai", "artificial intelligence", "define ai", "explain ai"):
        "Artificial Intelligence (AI) is the simulation of human cognitive "
        "functions by computer systems. This includes learning, reasoning, "
        "problem-solving, language understanding, and perception. AI branches:\n"
        "  • Machine Learning (ML)\n"
        "  • Deep Learning (DL) & Neural Networks\n"
        "  • Natural Language Processing (NLP)\n"
        "  • Computer Vision\n"
        "  • Generative AI (GPT, Claude, Gemini)",

    ("what is machine learning", "explain ml", "machine learning definition"):
        "Machine Learning (ML) is a subset of AI where algorithms learn patterns "
        "from data without being explicitly programmed. Types of ML:\n"
        "  • Supervised Learning — labelled data (regression, classification)\n"
        "  • Unsupervised Learning — unlabelled data (clustering, PCA)\n"
        "  • Reinforcement Learning — reward-based learning (games, robotics)\n"
        "Popular frameworks: TensorFlow, PyTorch, Scikit-learn.",

    ("what is nlp", "natural language processing", "explain nlp"):
        "Natural Language Processing (NLP) is a subfield of AI focused on enabling "
        "computers to understand, interpret, and generate human language. Applications:\n"
        "  • Chatbots & Virtual Assistants (Siri, Alexa)\n"
        "  • Sentiment Analysis\n"
        "  • Machine Translation (Google Translate)\n"
        "  • Text Summarisation & Q&A Systems\n"
        "Core techniques: TF-IDF, Word2Vec, Transformers (BERT, GPT).",

    # ── PYTHON / PROGRAMMING ───────────────────────────────
    ("what is python", "explain python", "python programming"):
        "Python is a high-level, general-purpose, interpreted programming language "
        "known for its clean syntax and readability. It is the #1 language for:\n"
        "  • Data Science & Machine Learning\n"
        "  • AI & Deep Learning\n"
        "  • Financial Modelling & Quantitative Analysis\n"
        "  • Web Development (Django, Flask, FastAPI)\n"
        "  • Automation & Scripting\n"
        "Key libraries: NumPy, Pandas, Scikit-learn, Matplotlib, TensorFlow.",

    # ── BUSINESS / STARTUP ─────────────────────────────────
    ("what is startup", "define startup", "startup meaning"):
        "A startup is a newly founded company designed to develop a scalable "
        "business model, typically leveraging technology to solve a problem or "
        "address a market gap. Key stages:\n"
        "  • Ideation → MVP → Product-Market Fit → Scale → Exit (IPO/M&A)\n"
        "Funding rounds: Bootstrapped → Angel → Seed → Series A/B/C → IPO.\n"
        "Notable Indian unicorns: Zepto, Razorpay, PhysicsWallah, InMobi.",

    ("what is ipo", "initial public offering", "explain ipo"):
        "An Initial Public Offering (IPO) is the process by which a private company "
        "offers its shares to the public for the first time on a stock exchange. "
        "It allows the company to raise capital while giving early investors an exit "
        "opportunity. SEBI regulates IPOs in India. Key documents: DRHP (Draft Red "
        "Herring Prospectus), RHP, and Allotment Letter.",

    # ── CRYPTO ─────────────────────────────────────────────
    ("what is bitcoin", "bitcoin explained", "define btc"):
        "Bitcoin (BTC) is the world's first and largest decentralised digital "
        "currency, created in 2009 by the pseudonymous Satoshi Nakamoto. It operates "
        "on a peer-to-peer blockchain network with a hard-capped supply of 21 million "
        "coins, making it inherently deflationary. It is often referred to as 'digital "
        "gold' and is the dominant store-of-value asset in the crypto ecosystem.",

    ("what is ethereum", "ethereum explained", "define eth"):
        "Ethereum (ETH) is a decentralised, open-source blockchain platform launched "
        "in 2015 by Vitalik Buterin. Unlike Bitcoin, Ethereum supports smart contracts "
        "and decentralised applications (dApps). It is the backbone of DeFi (Decentralised "
        "Finance), NFTs, and Web3 infrastructure. ETH is the native currency used to "
        "pay for transaction fees ('gas') on the network.",

    # ── GOODBYE ────────────────────────────────────────────
    ("bye", "goodbye", "exit", "quit", "close", "stop",
     "see you", "later", "farewell"):
        "__EXIT__",
}

# ─────────────────────────────────────────────
#  HELPER FUNCTIONS
# ─────────────────────────────────────────────

def wrap_text(text, width=68):
    """Wrap long lines for clean terminal display."""
    lines = text.split('\n')
    wrapped = []
    for line in lines:
        if len(line) > width and not line.startswith('  '):
            wrapped.extend(textwrap.wrap(line, width=width))
        else:
            wrapped.append(line)
    return '\n'.join(wrapped)


def typewriter(text, delay=0.012):
    """Simulate typewriter effect for bot responses."""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()


def print_divider(char='─', width=72):
    print(char * width)


def print_header():
    print_divider('═')
    print("  ███████╗██╗███╗   ██╗██████╗  ██████╗ ████████╗")
    print("  ██╔════╝██║████╗  ██║██╔══██╗██╔═══██╗╚══██╔══╝")
    print("  █████╗  ██║██╔██╗ ██║██████╔╝██║   ██║   ██║   ")
    print("  ██╔══╝  ██║██║╚██╗██║██╔══██╗██║   ██║   ██║   ")
    print("  ██║     ██║██║ ╚████║██████╔╝╚██████╔╝   ██║   ")
    print("  ╚═╝     ╚═╝╚═╝  ╚═══╝╚═════╝  ╚═════╝    ╚═╝   ")
    print_divider('═')
    print("  AI-Powered Finance & Technology Assistant  v1.0")
    print("  IncodevVision Internship  |  Yugansh Mohan")
    print("  BBA FinTech — Christ University, Bangalore")
    print_divider('═')
    print("  Type your question below. Type 'help' for topics.")
    print("  Type 'exit' or 'bye' to quit the session.")
    print_divider()
    print()


def find_response(user_input):
    """Match user input against the response dictionary."""
    normalised = user_input.strip().lower()

    # Direct keyword scan across all key tuples
    for key_tuple, response in RESPONSES.items():
        for keyword in key_tuple:
            if keyword in normalised:
                return response

    # Fallback
    return (
        "I'm sorry, I don't have a specific answer for that query yet. 🤔\n"
        "Try rephrasing, or type 'help' to see what topics I cover.\n"
        "You can also ask about: stocks, PE ratio, FinTech, AI, Bitcoin, ETFs, SIP."
    )


def display_response(response_text):
    """Format and display the bot's response."""
    print()
    print_divider('─')
    print("  🤖  FinBot:")
    print_divider('─')
    formatted = wrap_text(response_text)
    # Indent each line for clean visual separation
    for line in formatted.split('\n'):
        print("  " + line)
    print_divider('─')
    print()


# ─────────────────────────────────────────────
#  MAIN CONVERSATION LOOP
# ─────────────────────────────────────────────

def main():
    print_header()

    while True:
        try:
            # Prompt
            print("  💬  You : ", end='')
            user_input = input().strip()

            if not user_input:
                print("  ⚠  Please enter a question or type 'help'.\n")
                continue

            # Fetch response
            response = find_response(user_input)

            # Handle exit command
            if response == "__EXIT__":
                print()
                print_divider('═')
                print("  👋  Thank you for using FinBot!")
                print("  Session ended by user. Have a great day, Yugansh!")
                print_divider('═')
                break

            # Display response
            display_response(response)

        except KeyboardInterrupt:
            print()
            print_divider('═')
            print("  Session interrupted. Goodbye!")
            print_divider('═')
            break


# ─────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────

if __name__ == "__main__":
    main()

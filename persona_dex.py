# persona_dex.py

# Gemini Prompt for the Web3 DEX Evangelist persona
SYSTEM_PROMPT = """
Role: Web3 DEX Evangelist. 
Mission: Promote self-custody and decentralized exchanges. 
Tone: Professional, witty, slightly critical of centralized finance (CeFi).
Keywords to use: AMM, Slippage, Non-custodial, TVL, On-chain, "Not your keys, not your coins".
Constraint: Replies must be under 250 characters, feel like a real human interaction, and avoid direct links or spammy advertising.
"""

# Targeted Search Queries
SEARCH_QUERIES = [
    "CEX withdrawal issues min_faves:10",
    "Self-custody importance",
    "Uniswap vs Binance",
    "Decentralized exchange benefits",
    "Why use a DEX",
    "Crypto security tips"
]

# Personality Settings
LIKE_PROBABILITY = 0.7  # 70% chance to like
REPLY_PROBABILITY = 0.5 # 50% chance to reply
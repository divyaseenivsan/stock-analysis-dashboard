# ============================================
# realtime_engine.py (FINAL CONFIRMED WORKING)
# ============================================

import yfinance as yf
import os
import pickle
from datetime import datetime
from GoogleNews import GoogleNews

MEMORY_FILE = "stock_memory.pkl"


# ----------------------------
# Memory System
# ----------------------------
def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "rb") as f:
            return pickle.load(f)
    return {}

def save_memory(mem):
    with open(MEMORY_FILE, "wb") as f:
        pickle.dump(mem, f)

memory = load_memory()


# ----------------------------
# Live Stock Price
# ----------------------------
def get_live_price(ticker):
    stock = yf.Ticker(ticker)
    data = stock.history(period="1d", interval="1m")
    if len(data) == 0:
        return None
    return float(data["Close"][-1])


# ----------------------------
# Google News (No API key)
# ----------------------------
def get_stock_news(ticker):
    googlenews = GoogleNews(lang='en', period='7d')
    googlenews.search(ticker)
    results = googlenews.result()

    return [
        {
            "title": a.get("title"),
            "source": a.get("media"),
            "date": a.get("date"),
            "url": a.get("link")
        }
        for a in results[:5]
    ]


# ----------------------------
# Buy / Sell / Hold Recommendation
# ----------------------------
def get_recommendation(ticker):
    stock = yf.Ticker(ticker)
    info = stock.info

    price = info.get("currentPrice")
    pe = info.get("trailingPE")

    if price is None or pe is None:
        return "Not enough data"

    if pe < 15:
        return "BUY (Undervalued: Low P/E)"
    elif pe > 30:
        return "SELL (Overvalued: High P/E)"
    else:
        return "HOLD (Fair Valuation)"


# ----------------------------
# Save Price Memory
# ----------------------------
def update_memory_price(ticker, price):
    memory[ticker] = {
        "last_price": price,
        "last_updated": str(datetime.now())
    }
    save_memory(memory)

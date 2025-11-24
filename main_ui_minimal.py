import tkinter as tk
from tkinter import ttk
from tkinter.scrolledtext import ScrolledText
import yfinance as yf
from GoogleNews import GoogleNews

# -------------------------
# GUI Class
# -------------------------
class StockAnalysisDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Stock Analysis Dashboard")
        self.root.geometry("900x600")

        self.create_widgets()

    # -------------------------
    # UI Elements
    # -------------------------
    def create_widgets(self):
        frame = ttk.Frame(self.root)
        frame.pack(pady=10)

        ttk.Label(frame, text="Stock Ticker:").grid(row=0, column=0)
        self.ticker_entry = ttk.Entry(frame, width=10)
        self.ticker_entry.grid(row=0, column=1, padx=5)

        self.refresh_btn = ttk.Button(frame, text="Refresh Data", command=self.refresh_data)
        self.refresh_btn.grid(row=0, column=2, padx=5)

        # Price & Recommendation
        self.price_label = ttk.Label(self.root, text="Price: --", font=("Arial", 14))
        self.price_label.pack(pady=2)

        self.pe_label = ttk.Label(self.root, text="P/E Ratio: --", font=("Arial", 12))
        self.pe_label.pack(pady=2)

        self.recommend_label = ttk.Label(self.root, text="Recommendation: --", font=("Arial", 12))
        self.recommend_label.pack(pady=2)

        self.dividend_label = ttk.Label(self.root, text="Dividend Yield: --", font=("Arial", 12))
        self.dividend_label.pack(pady=2)

        self.marketcap_label = ttk.Label(self.root, text="Market Cap: --", font=("Arial", 12))
        self.marketcap_label.pack(pady=2)

        self.week52_label = ttk.Label(self.root, text="52-Week High/Low: --", font=("Arial", 12))
        self.week52_label.pack(pady=2)

        self.eps_label = ttk.Label(self.root, text="EPS: --", font=("Arial", 12))
        self.eps_label.pack(pady=2)

        # News
        ttk.Label(self.root, text="Latest News", font=("Arial", 12)).pack(pady=5)
        self.news_box = ScrolledText(self.root, width=100, height=10, font=("Arial", 10))
        self.news_box.pack(pady=5)

    # -------------------------
    # Refresh live data
    # -------------------------
    def refresh_data(self):
        ticker = self.ticker_entry.get().upper()
        if not ticker:
            return

        stock = yf.Ticker(ticker)
        info = stock.info

        price = info.get("regularMarketPrice")
        self.price_label.config(text=f"Price: ${price:.2f}" if price else "Price: --")

        pe = info.get("trailingPE")
        self.pe_label.config(text=f"P/E Ratio: {pe:.2f}" if pe else "P/E Ratio: --")

        self.recommend_label.config(text=f"Recommendation: {self.get_recommendation(pe)}")

        dividend = info.get("dividendYield")
        if dividend is not None:
            dividend *= 100
        self.dividend_label.config(text=f"Dividend Yield: {dividend:.2f}%" if dividend else "Dividend Yield: --")

        marketcap = info.get("marketCap")
        if marketcap:
            if marketcap >= 1e12:
                marketcap_str = f"{marketcap/1e12:.2f}T"
            elif marketcap >= 1e9:
                marketcap_str = f"{marketcap/1e9:.2f}B"
            elif marketcap >= 1e6:
                marketcap_str = f"{marketcap/1e6:.2f}M"
            else:
                marketcap_str = str(marketcap)
        else:
            marketcap_str = "--"
        self.marketcap_label.config(text=f"Market Cap: {marketcap_str}")

        week_high = info.get("fiftyTwoWeekHigh")
        week_low = info.get("fiftyTwoWeekLow")
        self.week52_label.config(text=f"52-Week High/Low: {week_high}/{week_low}" if week_high and week_low else "52-Week High/Low: --")

        eps = info.get("trailingEps")
        self.eps_label.config(text=f"EPS: {eps:.2f}" if eps else "EPS: --")

        self.update_news(ticker)

    # -------------------------
    # Recommendation
    # -------------------------
    def get_recommendation(self, pe):
        if pe is None:
            return "Not enough data"
        elif pe < 15:
            return "BUY"
        elif pe > 30:
            return "SELL"
        else:
            return "HOLD"

    # -------------------------
    # Fetch news
    # -------------------------
    def update_news(self, ticker):
        self.news_box.delete("1.0", tk.END)
        try:
            googlenews = GoogleNews(lang='en', period='7d')
            googlenews.search(ticker)
            results = googlenews.result()
            for n in results[:5]:
                title = n.get("title")
                source = n.get("media")
                link = n.get("link")
                self.news_box.insert(tk.END, f"{title} ({source})\n{link}\n\n")
        except:
            self.news_box.insert(tk.END, "Error fetching news")

# -------------------------
# Run GUI
# -------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = StockAnalysisDashboard(root)
    root.mainloop()

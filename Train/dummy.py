import time
import random

class PortfolioTracker:
    def __init__(self, initial_funds):
        self.balance = initial_funds
        self.assets = {}  # {Ticker: {'shares': int, 'avg_cost': float}}
        self.history = []

    def get_market_price(self, ticker):
        # Simulated live price fetch (adds or subtracts 5% randomly)
        base_prices = {"AAPL": 175.0, "TSLA": 240.0, "BTC": 65000.0, "GOOG": 140.0}
        price = base_prices.get(ticker, 100.0)
        volatility = price * random.uniform(-0.05, 0.05)
        return round(price + volatility, 2)

    def buy_stock(self, ticker, shares):
        price = self.get_market_price(ticker)
        cost = price * shares
        
        if cost > self.balance:
            print(f"FAILED: Insufficient funds for {shares} shares of {ticker}.")
            return

        self.balance -= cost
        if ticker in self.assets:
            total_shares = self.assets[ticker]['shares'] + shares
            new_avg = ((self.assets[ticker]['avg_cost'] * self.assets[ticker]['shares']) + cost) / total_shares
            self.assets[ticker] = {'shares': total_shares, 'avg_cost': new_avg}
        else:
            self.assets[ticker] = {'shares': shares, 'avg_cost': price}
        
        self.history.append(f"BOUGHT {shares} {ticker} at ${price}")
        print(f"SUCCESS: Purchased {shares} shares of {ticker}.")

    def sell_stock(self, ticker, shares):
        if ticker not in self.assets or self.assets[ticker]['shares'] < shares:
            print(f"FAILED: Not enough shares of {ticker} to sell.")
            return

        price = self.get_market_price(ticker)
        revenue = price * shares
        self.balance += revenue
        self.assets[ticker]['shares'] -= shares
        
        if self.assets[ticker]['shares'] == 0:
            del self.assets[ticker]
            
        self.history.append(f"SOLD {shares} {ticker} at ${price}")
        print(f"SUCCESS: Sold {shares} shares of {ticker}.")

    def display_report(self):
        print("\n" + "="*50)
        print(f"PORTFOLIO REPORT - {time.strftime('%H:%M:%S')}")
        print("="*50)
        print(f"Cash Balance: ${self.balance:,.2f}")
        print("-" * 50)
        
        total_equity = 0
        print(f"{'TICKER':<8} {'SHARES':<8} {'AVG COST':<12} {'CURR PRICE':<12} {'P/L %'}")
        
        for ticker, data in self.assets.items():
            curr_p = self.get_market_price(ticker)
            equity = curr_p * data['shares']
            total_equity += equity
            pl_pct = ((curr_p - data['avg_cost']) / data['avg_cost']) * 100
            
            print(f"{ticker:<8} {data['shares']:<8} ${data['avg_cost']:<11.2f} "
                  f"${curr_p:<11.2f} {pl_pct:>+.2f}%")
        
        print("-" * 50)
        print(f"Total Portfolio Value: ${self.balance + total_equity:,.2f}")
        print("="*50 + "\n")

def main():
    # Initialize with $10,000
    my_bot = PortfolioTracker(10000.0)
    
    # Simulate some activity
    actions = [
        ("BUY", "AAPL", 10),
        ("BUY", "TSLA", 5),
        ("BUY", "BTC", 0.05),
        ("SELL", "AAPL", 5),
        ("BUY", "GOOG", 20)
    ]

    print("Simulating market trades...")
    for action, ticker, amt in actions:
        time.sleep(0.5) # Simulate network delay
        if action == "BUY":
            my_bot.buy_stock(ticker, amt)
        else:
            my_bot.sell_stock(ticker, amt)
            
    my_bot.display_report()
    
    print("Recent History:")
    for entry in my_bot.history:
        print(f"- {entry}")

if __name__ == "__main__":
    main()

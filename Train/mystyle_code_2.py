import time 
import random 

class Portofolio:

    def __init__(self,balance):
        self.balance = balance 
        self.shares = {}
        self.history = []
        

    def get_live_price(self,ticker):

        prices = {
            "AAPL":175,
            "TSLA":240,
            "BTC":65000,
            "GOOG":140
        }

        current_price = prices.get(ticker,100)

        change = current_price*(random.uniform(-0.05,0.05))

        return round(current_price+change,2)


    def buy(self,ticker,shares):
        price = self.get_live_price(ticker)
        total = price*shares

        if total>self.balance:
            print(f"FAILED: Insufficient funds for {shares} shares of {ticker}.")
            return 
        
        self.balance = self.balance-total

        if ticker in self.shares:
            old_share = self.shares[ticker]["shares"]
            old_avg = self.shares[ticker]["avg_cost"]

            new_total = (old_share*old_avg)+(shares*price)
            new_avg = new_total/(old_share+shares)

            self.shares[ticker] = {"shares":old_share+shares,"avg_cost":new_avg}

        else:
            self.shares[ticker] = {"shares":shares,"avg_cost":price}

        self.history.append(f"BOUGHT {shares} {ticker} at ${price}")
        print(f"SUCCESS: Purchased {shares} shares of {ticker}.")


    def sell(self,ticker,shares):
        if ticker not in self.shares or self.shares[ticker]["shares"]<shares:
            print(f"FAILED: Not enough shares of {ticker} to sell.")
            return 
        
        price = self.get_live_price(ticker)
        total = price*shares

        self.balance = self.balance+total

        old_share = self.shares[ticker]["shares"]
        self.shares[ticker] = {"shares":old_share-shares}

        if old_share-shares==0:
            del self.shares[ticker]

        self.history.append(f"SOLD {shares} {ticker} at ${price}")
        print(f"SUCCESS: Sold {shares} shares of {ticker}.")

    def report(self):
        print("\n"+"="*50)
        print(f"PORTFOLIO REPORT - {time.strftime('%H:%M:%S')}")
        print("="*50)
        print(f"Cash Balance: ${self.balance:,.2f}")
        print("-"*50)

        total_value = 0

        print(f"{'TICKER':<8} {'SHARES':<8} {'AVG COST':<12} {'CURR PRICE':<12} {'P/L %'}")

        for i,j in self.shares.items():

            cur_price = self.get_live_price(i)
            total_value = cur_price*j["shares"]
            total_value = total_value + self.balance

            avg_cost = j["avg_cost"]

            profit_loss = ((cur_price-avg_cost)/avg_cost)*100

            print(f"{i:<8} {j['shares']:<8} ${avg_cost:<11.2f} ${cur_price:<11.2f} {profit_loss:>+.2f}%")

        print("-"*50)
        print(f"Total Portfolio Value: ${self.balance+total_value:,.2f}")
        print("="*50+"\n")


if __name__=="__main__":
    my_bot = Portofolio(10000.0)

    actions = [
        ("BUY","AAPL",10),
        ("BUY","TSLA",5),
        ("BUY","BTC",0.05),
        ("SELL","AAPL",5),
        ("BUY","GOOG",20)
    ]

    print("Simulating market trades...")

    for action,ticker,shares in actions:
        time.sleep(0.5)
        if action=="BUY":
            my_bot.buy(ticker,shares)
        else:
            my_bot.sell(ticker,shares)

    my_bot.report()

    print("Recent History:")

    for i in my_bot.history:
        print(f"- {i}")

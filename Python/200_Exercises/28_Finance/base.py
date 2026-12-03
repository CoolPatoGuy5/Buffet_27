#Run "pip install yfinance" in a terminal

import yfinance as yf


tickers = ["NTDOY", "AAPL", "KO", "TTWO", "MSFT", "AMZN", "RBLX", "TSLA", "CMG", "SBUX"]
print(tickers)

for x in range(0,10):
    stock = yf.Ticker(tickers[x])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info

    print(info["longName"])
    print(info["website"])
    print(tickers[x] + " Current Price:", current_price)


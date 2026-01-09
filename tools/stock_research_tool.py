import yfinance as yf
from crewai.tools import tool

@tool("Live stock information Tool")
def get_stockPrice(stock_symbol: str) -> str:
    """
    Retrieve the latest stock price and other relevant info for a given stock symbol using Yahoo Finance.

    Parameters:
      stock_symbol (str): The ticket symbol of the stock (e.g., AAPL, TSLA, MSFT).

    Returns:
        str: A summary of the stock's current price, daily chnage, and other key data.
    """

    stock =yf.Ticker(stock_symbol)

    info = stock.info

    current_price = info.get("regularMarketPrice")
    change = info.get("regularMarketChange")
    change_percent = info.get("regularMarketChangePercent")
    currency = info.get("currency", "USD")

    if current_price is None:
        return f"Could not retrieve data for stock symbol: {stock_symbol}"
    
    return (
        f"Stock: {stock_symbol.upper()}\n"
        f"Price: {current_price} {currency}\n"
        f"Change: {change} ({round(change_percent, 2)}%)"
    )

#print(get_stockPrice("AAPL"))  # Example usage
import yfinance as yf
import time

def get_stock_price(ticker):
    """
    Get the current stock price for a given ticker.
    """
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        current_price = info.get('currentPrice')
        market_cap = info.get('marketCap')
        pe_ratio = info.get('peRatio')
        dividend_yield = info.get('dividendYield')
        
        if current_price is None:
            # If currentPrice is not available, try to get the latest price
            hist = stock.history(period="1d")
            current_price = hist['Close'].iloc[-1] if not hist.empty else None
            
        if current_price is None:
            return "Error: Could not retrieve stock price"
        
        return {
            'ticker': ticker,
            'current_price': current_price,
            'market_cap': market_cap,
            'pe_ratio': pe_ratio,
            'dividend_yield': dividend_yield
        }
    except Exception as e:
        return f"Error: {str(e)}"


def check_multiple_stocks(tickers):
    """
    Check multiple stocks and return their prices.
    """
    results = {}
    for ticker in tickers:
        print(f"Checking {ticker}...")
        results[ticker] = get_stock_price(ticker)
        time.sleep(1)  # Add a small delay between requests to avoid rate limiting
    return results


def main():
    """
    Main function to demonstrate the stock price checker.
    """
    # List of stocks to check
    stocks = ['AAPL', 'GOOGL', 'MSFT', 'TSLA', 'AMZN']
    
    # Check the stocks
    results = check_multiple_stocks(stocks)
    
    # Print the results
    for ticker, data in results.items():
        print(f"\n=== {ticker} ===")
        if isinstance(data, dict):
            for key, value in data.items():
                if key == 'current_price':
                    print(f"{key}: ${value:.2f}")
                elif key == 'market_cap':
                    if value:
                        print(f"{key}: ${value:,}")
                    else:
                        print(f"{key}: N/A")
                elif key == 'pe_ratio':
                    if value:
                        print(f"{key}: {value:.2f}")
                    else:
                        print(f"{key}: N/A")
                elif key == 'dividend_yield':
                    if value:
                        print(f"{key}: {value:.2%}")
                    else:
                        print(f"{key}: N/A")
                else:
                    print(f"{key}: {value}")
        else:
            print(data)

if __name__ == "__main__":
    main()

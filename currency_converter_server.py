from mcp.server.fastmcp import FastMCP

USD_TO_EUR_RATE = 0.93  # 1 USD = 0.93 EUR

# 1. Initialize the FastMCP server with a name.
mcp = FastMCP("CurrencyConverter")

@mcp.tool()
def convert_usd_to_eur(amount_usd: float) -> str:
    """
    Converts a given amount in USD to EUR using a fixed rate.
    
    Args:
        amount_usd: The amount in US Dollars to convert.
    
    Returns:
        A string describing the converted amount in Euros.
    """
    amount_eur = amount_usd * USD_TO_EUR_RATE
    return f"${amount_usd:.2f} USD is equal to €{amount_eur:.2f} EUR."

# 2. Start the server to make the tool available to MCP clients.
if __name__ == "__main__":
    mcp.run(transport="stdio")
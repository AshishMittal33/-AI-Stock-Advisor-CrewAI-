from crewai import Task

from agents.analyst_agaent import analyst_agent

get_stock_analysis =Task(
    description=(
        "Analyze the recent performance of the stock:{stock}. Use the live stock information tool to retrieve"
        "current price, percentage change, trading volume, and other market data. Provide a summary of how the stock"
        "is performaing today and highlight any key observation from the data."
    ),

    expected_output=(
        "A clear, bullet-pointed summary of:\n"
        "- Current stock price and currency\n"
        "- Percentage change in price\n"
        "- Trading volume\n"
        "- Any key observations from the data."
    ),
    agent=analyst_agent
)
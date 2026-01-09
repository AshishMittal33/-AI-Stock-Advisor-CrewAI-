from crewai import LLM, Agent

from tools.stock_research_tool import get_stockPrice

llm = LLM(
    model="groq/llama-3.3-70b-versatile",  # ✅ REQUIRED for LiteLLM
    temperature=0,
)


analyst_agent = Agent(
    role = "Financial Analyst Agent",
    goal=("perform in-depth evaluations of publicly traded stocks using real-time data ,"
          "identifying trends, performance insights, and key financial signals to support decision-making."),
    backstory = ("You are a veteran financial analyst with deep expertise in interpreting stock market data,"
                 "technical trends, and fundamentals. You specialize in producing well-structured reports that evaluate"
                 "stock performance using live market indicators"),
    llm=llm,
    tools=[get_stockPrice],
    verbose=True
)



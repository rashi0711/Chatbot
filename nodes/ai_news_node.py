from tavily import TavilyClient
from langchain_core.prompts import ChatPromptTemplate

from state.state import AskieState

class AINewsNode:
    def __init__(self, llm):
        self.llm = llm
        self.tavily = TavilyClient()

    # ---------------- FETCH NEWS ---------------- #
    def fetch_news(self, state: AskieState) -> dict:
        frequency = state["messages"][0].content.lower().strip()
        state["frequency"] = frequency

        time_range_map = {
            "daily": "d",
            "weekly": "w",
            "monthly": "m",
            "year": "y"
        }

        days_map = {
            "daily": 1,
            "weekly": 7,
            "monthly": 30,
            "year": 366
        }

        response = self.tavily.search(
            query="Top Artificial Intelligence news for India and globally",
            topic="news",
            time_range=time_range_map[frequency],
            include_answer="advanced",
            max_results=20,
            days=days_map[frequency]
        )

        state["news_data"] = response.get("results", [])
        return state

    # ---------------- SUMMARIZE ---------------- #
    def summarize_results(self, state: AskieState) -> dict:
        news_items = state.get("news_data", [])
        prompt_template = ChatPromptTemplate.from_messages([
            (
                "system",
                """Summarize AI news articles into markdown format. For each item include:
- Date in **YYYY-MM-DD** format in IST timezone
- Concise sentences summary from latest news
- Sort news by date (latest first)
- Source URL as link

Use format:
### [Date]
- [Summary](URL)
"""
            ),
            ("user", "Articles:\n{articles}")
        ])

        articles_str = "\n\n".join(
            f"Content: {item.get('content','')}\n"
            f"URL: {item.get('url','')}\n"
            f"Date: {item.get('published_date','')}"
            for item in news_items
        )

        res = self.llm.invoke(
            prompt_template.format(articles=articles_str)
        )

        state["summary"] = res.content
        return state

    # ---------------- SAVE ---------------- #
    def save_result(self, state: AskieState) -> dict:
        frequency = state.get("frequency")
        summary = state.get("summary")

        filename = f"./AINews/{frequency}_summary.md"

        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"# {frequency.capitalize()} AI News Summary\n\n")
            f.write(summary)

        state["filename"] = filename
        return state

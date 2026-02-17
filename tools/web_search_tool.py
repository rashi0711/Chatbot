from langchain_tavily import TavilySearch
class Tools:

    def get_tools(self):
        tools=[]
        tavily = TavilySearch(
        max_results=5)
        tools=[tavily]
        return tools
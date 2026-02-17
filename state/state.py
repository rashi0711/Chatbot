from typing import List, TypedDict,Annotated
from langgraph.graph.message import add_messages
from langchain_core.messages import AnyMessage
class AskieState(TypedDict):
     messages:Annotated[list[AnyMessage],add_messages]
     frequency: str
     news_data: List[dict]
     summary: str
     filename: str
from langgraph.graph import StateGraph,START,END
from langgraph.checkpoint.memory import MemorySaver
from nodes.llm_node import ChatBotNode
import streamlit as st
from nodes.ai_news_node import AINewsNode
from tools.web_search_tool import Tools
from state.state import AskieState
from langgraph.prebuilt import ToolNode,tools_condition
class GraphBuilder:
    def __init__(self,model):
        self.graph_builder=StateGraph(AskieState)
        self.model=model

    def set_graph_with_tools(self):
        self.graph_builder.add_node("Askie",ChatBotNode(self.model,Tools().get_tools()).invoke_model_with_tools)
        self.graph_builder.add_node("tools",ToolNode(Tools().get_tools()))
        self.graph_builder.add_edge(START,"Askie")
        self.graph_builder.add_conditional_edges("Askie",tools_condition)
        self.graph_builder.add_edge("tools","Askie")
        self.graph_builder.add_edge("Askie",END)
        if "memory" not in st.session_state:
            st.session_state["memory"] = MemorySaver()
        graph=self.graph_builder.compile(checkpointer=st.session_state["memory"])
        return graph
    
    def set_AI_news(self):
        self.graph_builder.add_node("fetch_news",AINewsNode(self.model).fetch_news)
        self.graph_builder.add_node("summarize_results",AINewsNode(self.model).summarize_results)
        self.graph_builder.add_node("save_results",AINewsNode(self.model).save_result)
        self.graph_builder.add_edge(START,"fetch_news")
        self.graph_builder.add_edge("fetch_news","summarize_results")
        self.graph_builder.add_edge("summarize_results","save_results")
        self.graph_builder.add_edge("save_results",END)
        if "memory" not in st.session_state:
            st.session_state["memory"] = MemorySaver()
        graph=self.graph_builder.compile(checkpointer=st.session_state["memory"])
        return graph
    
    def set_graph(self):
        self.graph_builder.add_node("Askie",ChatBotNode(self.model,[]).invoke_model)
        self.graph_builder.add_edge(START,"Askie")
        self.graph_builder.add_edge("Askie",END)
        if "memory" not in st.session_state:
            st.session_state["memory"] = MemorySaver()
        graph=self.graph_builder.compile(checkpointer=st.session_state["memory"])
        return graph
    
    def invoke_graph_usecases(self,usecase:str):
        if usecase=="Chatbot":
            return self.set_graph()
        elif usecase =="Chatbot With Web":
            return self.set_graph_with_tools()
        elif usecase=="AI news":
            return self.set_AI_news()
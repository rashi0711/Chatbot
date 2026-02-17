from graph.graph_builder import GraphBuilder
from llm.set_llm_model import SetLLM
from ui.display_res import Display_Result
from ui.load_ui import LoadUI
from langchain_core.messages import HumanMessage
import streamlit as st

def loadAskie():
    controls=LoadUI().loadAskieUI()
    if not controls:
        st.error("Error loading all controls")
        return
    if st.session_state.IsFetchButtonClicked:
        user_msg=st.session_state.time_frame
    else:
        user_msg=st.chat_input("Hi! Is there anything i can help you with?")
    if user_msg:
        llm=SetLLM(controls).set_llm_model()
        usecase=controls.get("usecases")
        if not usecase:
            st.error("No usecase provided")
            return 
        if "graph" not in st.session_state:
            builder = GraphBuilder(llm)
            st.session_state["graph"] = builder.invoke_graph_usecases(usecase)

        if "thread_id" not in st.session_state:
            st.session_state["thread_id"] = "chat-1"

        config = { "configurable": {"thread_id": st.session_state["thread_id"] }}
        res=st.session_state["graph"].invoke({"messages":[HumanMessage(content=user_msg)]},config)
        Display_Result(res,user_msg,usecase).display_res()
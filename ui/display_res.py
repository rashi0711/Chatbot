import streamlit as st
from langchain_core.messages import AIMessage,HumanMessage

class Display_Result:
    def __init__(self,res,user_msg,usecase):
        self.res=res
        self.user_msg = user_msg
        self.usecase=usecase
    def display_res(self):
        if self.usecase=="Chatbot" or self.usecase=="Chatbot With Web":
            messages = self.res.get("messages", [])

            for msg in messages:
                if isinstance(msg, HumanMessage):
                    with st.chat_message("user"):
                        st.write(msg.content)

                elif isinstance(msg, AIMessage):
                    with st.chat_message("assistant"):
                        st.write(msg.content)
        else:
            frequency=self.user_msg
            with st.spinner("Fetching and loading news"):
                AI_NEWS_PATH=f"./AINews/{frequency}_summary.md"
                with open(AI_NEWS_PATH,"r", encoding="utf-8") as f:
                    markdown_content=f.read()
                    st.markdown(markdown_content,unsafe_allow_html=True)

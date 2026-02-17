import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq

class SetLLM:
    def __init__(self,user_controls):
        self.user_controls=user_controls

    def set_llm_model(self):
        selected_llm=self.user_controls.get("selected_llm")
        if selected_llm=="ChatGPT":
            selected_model=self.user_controls.get("selected_chatgpt_models")
            chatgpt_api_key = self.user_controls.get("OPENAI_API_KEY", "").strip()
            if not selected_model:
                st.error("No model selected")
                return None
            if not chatgpt_api_key:
                st.error("No api key found")
                return None
            llm_model=ChatOpenAI(model=selected_model,api_key=chatgpt_api_key)
            
        elif selected_llm=="GROQ":
            selected_model=self.user_controls.get("selected_groq_models")
            groq_api_key = self.user_controls.get("GROQ_API_KEY", "").strip()
            if not selected_model:
                st.error("No model selected")
                return None
            if not groq_api_key:
                st.error("No api key found")
                return None
            llm_model=ChatGroq(model=selected_model,api_key=groq_api_key)
        return llm_model
   
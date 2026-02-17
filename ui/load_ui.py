from uiconfig import Config
import streamlit as st
import os
class LoadUI:
    def __init__(self):
        self.config=Config()
        self.user_controls={}
    def loadAskieUI(self):
        st.set_page_config(page_title=self.config.get_pageTitle(),layout="wide")
        st.header(self.config.get_pageTitle())
        st.session_state["time_frame"]=''
        st.session_state["IsFetchButtonClicked"]=False
        with st.sidebar:
            llm=self.config.get_llm()
            usecases=self.config.get_usecases()
            self.user_controls["selected_llm"]=st.selectbox("Select LLM to use",llm)
            if self.user_controls["selected_llm"]=="ChatGPT":
                chatgpt_models=self.config.get_chatgpt_models()
                self.user_controls["selected_chatgpt_models"]=st.selectbox("Select ChatGPT model to use",chatgpt_models)
                self.user_controls["OPENAI_API_KEY"]=st.session_state["OPENAI_API_KEY"]=st.text_input("API key",type="password")
                if not self.user_controls["OPENAI_API_KEY"]:
                    st.warning("Please enter valid OpenAI API key")
            elif self.user_controls["selected_llm"]=="GROQ":
                groq_models=self.config.get_groq_models()
                self.user_controls["selected_groq_models"]=st.selectbox("Select GROQ model to use",groq_models)
                self.user_controls["GROQ_API_KEY"]=st.session_state["GROQ_API_KEY"]=st.text_input("API key",type="password")
                if not self.user_controls["GROQ_API_KEY"]:
                    st.warning("Please enter valid GROQ API key")
            self.user_controls["usecases"]=st.selectbox("Select usecases",usecases)
            if self.user_controls["usecases"] =="Chatbot With Web" or self.user_controls["usecases"] =="AI news":
                os.environ["TAVILY_API_KEY"]=self.user_controls["TAVILY_API_KEY"]=st.session_state["TAVILY_API_KEY"]=st.text_input("Tavily API key",type="password")
                if not self.user_controls["TAVILY_API_KEY"]:
                    st.warning("Please enter valid TAVILY API KEY")
            if self.user_controls["usecases"] =="AI news":
                st.subheader("AI News Explorer" )
                with st.sidebar:
                    time_frame=st.selectbox("Select Time Frame",["Daily","Weekly","Monthly"],index=0)
                if st.button("Fetch latest news on AI News",use_container_width=True):
                    st.session_state.IsFetchButtonClicked=True
                    st.session_state.time_frame=time_frame
        return self.user_controls


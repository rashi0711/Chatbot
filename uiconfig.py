from configparser import ConfigParser


class Config:
    def __init__(self,config_file="D://Python//Langchain//projects//Askie_Chatbot//ui//uiconfig.ini"):
        self.config=ConfigParser()
        self.config.read(config_file)
    def get_pageTitle(self):
        return self.config["DEFAULT"].get("PAGE_TITLE")
    def get_llm(self):
        return self.config["DEFAULT"].get("LLM").split(",")
    def get_chatgpt_models(self):
        return self.config["DEFAULT"].get("CHATGPT_MODELS").split(",")
    def get_groq_models(self):
        return self.config["DEFAULT"].get("GROQ_MODELS").split(",")
    def get_usecases(self):
        return self.config["DEFAULT"].get("USECASES").split(",")
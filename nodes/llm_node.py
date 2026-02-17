from state.state import AskieState


class ChatBotNode:
    def __init__(self,model,tools):
        self.model=model
        self.tools=tools
    def invoke_model(self,state:AskieState)->dict:
        return {"messages":self.model.invoke(state["messages"])}
    def invoke_model_with_tools(self,state:AskieState)->dict:
        llm_bind_tools = self.model.bind_tools(tools=self.tools)

        return {"messages":llm_bind_tools.invoke(state["messages"])}
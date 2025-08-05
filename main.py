from dotenv import load_dotenv
load_dotenv()
import getpass
import os

#Api Key Check
if not os.environ.get("GOOGLE_API_KEY"):
  os.environ["GOOGLE_API_KEY"] = getpass.getpass("Enter API key for Google Gemini: ")

#langchain and langgraph imports
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import START, MessagesState, StateGraph


model = init_chat_model("gemini-2.5-flash", model_provider="google_genai")
config = {"configurable": {"thread_id": "abc123"}} #for identification of unique conversation threads

#Initialize a graph
workflow_graph = StateGraph(state_schema= MessagesState)

#create a model node
def call_model(state: MessagesState):
    response = model.invoke(state["messages"])
    return {"messages": response}

workflow_graph.add_edge(START, "model")
workflow_graph.add_node("model", action=call_model)

#Adding the momory
memory = MemorySaver()
app = workflow_graph.compile(checkpointer=memory)



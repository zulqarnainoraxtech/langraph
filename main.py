from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class ChatState(TypedDict):
    message: str
    response: str
    
# create node     
def chatbot(state: ChatState):
    user_message = state["message"]
    return {
        "response": f"AI Assistant received: {user_message}"
    }    
    
# Initialize StateGraph    
graph_builder = StateGraph(ChatState)    

# Register the Node
graph_builder.add_node("chatbot", chatbot)

# Connect the Nodes
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)

# compile the graph 
graph = graph_builder.compile()

# execute the graph 
result = graph.invoke({
    "message": "Hello, how are you?",
    "response": ""
})
print(result)
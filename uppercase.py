from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class ChatState(TypedDict):
    message: str
    processed_message: str
    response: str
    
# Create three nodes
# Node 1: Process message    
def process_message(state: ChatState):
    print("Processing message...")
    
    return {
        "processed_message": state["message"].strip()
    }    
    
# Node 2: Convert to uppercase
def uppercase_message(state: ChatState):
    print("Converting message to uppercase...")
    
    return {
        "processed_message": state["processed_message"].upper()
    }    
    
# Node 3: Generate response
def generate_response(state: ChatState):
    print("Generating response...")

    return {
        "response": f"You said: {state['processed_message']}"
    }    
    
#  Build the graph
graph_builder = StateGraph(ChatState)

graph_builder.add_node("process_message", process_message)
graph_builder.add_node("uppercase_message", uppercase_message)
graph_builder.add_node("generate_response", generate_response)

graph_builder.add_edge(START, "process_message")
graph_builder.add_edge("process_message", "uppercase_message")
graph_builder.add_edge("uppercase_message", "generate_response")
graph_builder.add_edge("generate_response", END)

graph = graph_builder.compile()    

# Execute
result = graph.invoke({
    "message": "  hello langgraph  ",
    "processed_message": "",
    "response": ""
})

print(result)
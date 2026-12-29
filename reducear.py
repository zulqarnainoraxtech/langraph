from typing import TypedDict, Annotated
import operator

from langgraph.graph import StateGraph, START, END

class ChatState(TypedDict):
    messages: Annotated[list, operator.add]
    

def first_node(state: ChatState):
    print("Executing first node...")

    return {
        "messages": ["Hello from first node"]
    }


def second_node(state: ChatState):
    print("Executing second node...")

    return {
        "messages": ["Hello from second node"]
    }    
    
    
graph_builder = StateGraph(ChatState)

graph_builder.add_node("first_node", first_node)
graph_builder.add_node("second_node", second_node)

graph_builder.add_edge(START, "first_node")
graph_builder.add_edge("first_node", "second_node")
graph_builder.add_edge("second_node", END)

graph = graph_builder.compile()

result = graph.invoke({
    "messages": []
})

print(result)    
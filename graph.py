from typing import TypedDict, Literal
from langgraph.graph import StateGraph, END
from nodes import classify_node, rag_node, escalation_node

class AgentState(TypedDict):
    question: str
    classification: str
    answer: str

def define_graph():
    workflow = StateGraph(AgentState)
    
    # Add Nodes
    workflow.add_node("classifier", classify_node)
    workflow.add_node("rag", rag_node)
    workflow.add_node("escalation", escalation_node)
    
    # Set Entry Point
    workflow.set_entry_point("classifier")
    
    # Conditional Edges
    def route_decision(state):
        return state["classification"]
        
    workflow.add_conditional_edges(
        "classifier",
        route_decision,
        {
            "PRODUCT": "rag",
            "RETURNS": "escalation",
            "ESCALATE": "escalation"
        }
    )
    
    # Edge from RAG and Escalation to End
    workflow.add_edge("rag", END)
    workflow.add_edge("escalation", END)
    
    return workflow.compile()

graph_app = define_graph()

if __name__ == "__main__":
    # Test cases
    print("Testing Workflow...")
    
    # Case 1: Product
    print("\n--- Test 1: Product Question ---")
    inputs = {"question": "Does the TechGear SmartWatch Pro X have GPS?"}
    for output in graph_app.stream(inputs):
        for key, value in output.items():
            print(f"Node '{key}': {value}")

    # Case 2: Returns
    print("\n--- Test 2: Return Policy ---")
    inputs = {"question": "I want to return my earbuds, how do I do that?"}
    for output in graph_app.stream(inputs):
        for key, value in output.items():
            print(f"Node '{key}': {value}")
            
    # Case 3: Off-topic
    print("\n--- Test 3: Off-topic ---")
    inputs = {"question": "Who won the cricket match yesterday?"}
    for output in graph_app.stream(inputs):
        for key, value in output.items():
            print(f"Node '{key}': {value}")

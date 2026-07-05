from typing import Annotated, List, Tuple, Union
from langchain_openai import ChatOpenAI
from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage
from langgraph.graph import StateGraph, END
from typing_extensions import TypedDict
from pydantic import BaseModel
import functools

# Define the state object for the graph
class AgentState(TypedDict):
    messages: Annotated[List[BaseMessage], lambda x, y: x + y]
    next: str

# Schema for the supervisor's output
class RouteResponse(BaseModel):
    next: str

# Helper function to create an agent
def create_agent(llm: ChatOpenAI, tools: list, system_prompt: str):
    if tools:
        llm_with_tools = llm.bind_tools(tools)
    else:
        llm_with_tools = llm

    def agent_node(state):
        # Use SystemMessage for instructions
        result = llm_with_tools.invoke([SystemMessage(content=system_prompt)] + state["messages"])
        return {"messages": [result]}

    return agent_node

# Supervisor logic with structured output
def create_supervisor(llm: ChatOpenAI, agents: List[str]):
    options = ["FINISH"] + agents
    system_prompt = (
        "You are a supervisor tasked with managing a conversation between the"
        f" following workers: {agents}. Given the following user request,"
        " respond with the worker to act next. Each worker will perform a"
        " task and respond with their results and status. When finished,"
        " respond with FINISH."
    )

    # Use structured output for robust parsing
    structured_llm = llm.with_structured_output(RouteResponse)

    def supervisor_node(state):
        messages = [SystemMessage(content=system_prompt)] + state["messages"]
        response = structured_llm.invoke(messages)

        goto = response.next
        if goto not in options:
            goto = "FINISH"
        return {"next": goto}

    return supervisor_node

# This is the entry point to initialize the agent team
def initialize_team():
    # Note: Use a model that supports structured output
    llm = ChatOpenAI(model="gpt-4o")

    # Define specialized agents
    search_agent = create_agent(llm, [], "You are a web search expert. Help the user find information.")
    coder_agent = create_agent(llm, [], "You are a professional software engineer. Write high-quality code.")

    workflow = StateGraph(AgentState)
    workflow.add_node("Searcher", search_agent)
    workflow.add_node("Coder", coder_agent)
    workflow.add_node("supervisor", create_supervisor(llm, ["Searcher", "Coder"]))

    # Define edges
    for member in ["Searcher", "Coder"]:
        workflow.add_edge(member, "supervisor")

    conditional_map = {k: k for k in ["Searcher", "Coder"]}
    conditional_map["FINISH"] = END
    workflow.add_conditional_edges("supervisor", lambda x: x["next"], conditional_map)

    workflow.set_entry_point("supervisor")

    return workflow.compile()

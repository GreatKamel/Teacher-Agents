from langgraph.graph import StateGraph
from functools import partial

from State.Test_State import AgentState
from Nodes.Test_Nodes import agent_node

def build_graph(llm):
    graph = StateGraph(AgentState)

    graph.add_node('agent', partial(agent_node, llm=llm))
    graph.set_entry_point('agent')
    graph.set_finish_point('agent')

    return graph.compile()
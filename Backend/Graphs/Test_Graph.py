from langgraph.graph import StateGraph
from functools import partial

from Backend.State.Test_State import AgentState
from Backend.Nodes.Question_Generation_Nodes import missconception_agent_node, question_agent_node

def build_graph(misconception_llm, question_llm):
    graph = StateGraph(AgentState)

    graph.add_node('misconception_agent', partial(missconception_agent_node, llm=misconception_llm))
    graph.add_node('question_agent', partial(question_agent_node, llm=question_llm))

    graph.add_edge('misconception_agent', 'question_agent')

    graph.set_entry_point('misconception_agent')
    graph.set_finish_point('question_agent')

    return graph.compile()

def agent_node(state, llm):
    response = llm.invoke(state['question'])
    return {'answer': response.content}
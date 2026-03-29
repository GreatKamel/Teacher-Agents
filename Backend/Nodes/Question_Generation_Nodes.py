from Backend.RAG_System.RAG_Funcs import get_slide_context
from Backend.Tools.Promp_Generation import create_misconceptions_prompt, create_questionset_prompt


def missconception_agent_node(state, llm):
    prompt = state['question']

    context = get_slide_context(prompt, 2)

    refined_prompt = create_misconceptions_prompt(context)

    response = llm.invoke(refined_prompt)

    misconceptions = [m.misconception for m in response.misconceptions]
    print(misconceptions)

    return {'misconceptions': misconceptions}


def question_agent_node(state, llm):
    refined_prompt = create_questionset_prompt(state['misconceptions'])

    try:
        print('second')
        question_list = llm.invoke(refined_prompt)
        print('second done')
        return {'quiz': question_list.model_dump()}
    except AssertionError as e:
        # Retry-Logik oder Logging
        print(f"Validierungsfehler: {e}")
        raise
from Agents.Test_Agent import create_groq_llm
from dotenv import load_dotenv
from Graphs.Test_Graph import build_graph
import os


def main():
    load_dotenv()
    groq_key = os.getenv('GROQ_API_KEY')

    llm = create_groq_llm(groq_key)

    graph = build_graph(llm)

    result = graph.invoke({'question': 'Explain Germany in 10 words.'})
    print(result['answer'])

if __name__ == '__main__':
    main()
import os
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama
import dotenv

MODEL = 'openai/gpt-oss-120b'
#MODEL = 'llama-3.1-8b-instant'

def create_groq_llm(groq_key: str):
    llm = ChatGroq(
        model=MODEL,
        temperature=0,
        max_tokens=16000,
        api_key=groq_key,
    )

    return llm

def create_ollama_llm():
    llm = ChatOllama(
        model='qwen3:8b',
        temperature=0.2,
    )

    return llm

if __name__ == '__main__':
    dotenv.load_dotenv()
    groq_key = os.getenv('GROQ_API_KEY')

    llm = create_groq_llm(groq_key)
    #llm = create_ollama_llm()

    messages = [
        (
            "system",
            "You are a helpful assistant that translates German to English. Translate the user sentence.",
        ),
        ("human", "Ich liebe programmieren."),
    ]
    ai_msg = llm.invoke(messages)
    print(ai_msg)

    print(ai_msg.content)
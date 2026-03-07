import os
from langchain_groq import ChatGroq
import dotenv

def create_groq_llm(groq_key: str):
    llm = ChatGroq(
        model='llama-3.1-8b-instant',
        temperature=0,
        max_tokens=100,
        api_key=groq_key,
    )

    return llm


if __name__ == '__main__':
    dotenv.load_dotenv()
    groq_key = os.getenv('GROQ_API_KEY')

    llm = create_groq_llm(groq_key)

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
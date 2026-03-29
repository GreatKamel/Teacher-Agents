from typing import TypedDict

from Backend.Structured_Outputs.Single_Choice_Structure import QuestionList


class AgentState(TypedDict):
    question: str
    misconceptions: list
    quiz: QuestionList
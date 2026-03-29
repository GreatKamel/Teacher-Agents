from pydantic import BaseModel, Field, model_validator
from typing import List


class Options(BaseModel):
    A: str
    B: str
    C: str
    D: str


class AnswerMapping(BaseModel):
    letter: str = Field(description="Buchstabe der falschen Antwort: 'A', 'B', 'C' oder 'D'")
    misconception: str = Field(description="Welcher Rechenfehler zu dieser Antwort führt")


class Question(BaseModel):
    tested_misconception: str
    question: str
    options: Options
    correct_answer: str = Field(description="Buchstabe der richtigen Antwort: 'A', 'B', 'C' oder 'D'")
    diagnostic_mapping: List[AnswerMapping] = Field(
        description="Nur die drei FALSCHEN Antworten mit ihrem Rechenweg"
    )

    @model_validator(mode="after")
    def fix_mapping(self):
        correct = self.correct_answer

        # Filtere correct_answer raus falls das Modell ihn reingepackt hat
        filtered = [m for m in self.diagnostic_mapping if m.letter != correct]

        # Dedupliziere nach Buchstabe (Modell schickt manchmal Duplikate)
        seen = set()
        deduped = []
        for m in filtered:
            if m.letter not in seen:
                seen.add(m.letter)
                deduped.append(m)

        self.diagnostic_mapping = deduped
        return self


class QuestionList(BaseModel):
    questions: List[Question]
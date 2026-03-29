from pydantic import BaseModel
from typing import List

class Misconception(BaseModel):
    misconception: str

class MisconceptionList(BaseModel):
    misconceptions: List[Misconception]
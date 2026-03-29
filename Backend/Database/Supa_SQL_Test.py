import os
import random

from dotenv import load_dotenv
from pyiceberg.expressions.parser import NULL
from supabase import create_client, Client
import pandas as pd

#Supabase docs: https://supabase.com/docs/reference/python/eq

load_dotenv()

url = os.getenv("SUPABASE_SQL_URL")
key = os.getenv("SUPABASE_SQL_KEY")

supabase = create_client(url, key)

#tables are students, templates, misconceptions, questions, answer_options, student_answers


# -----------------------------
# STUDENTS
# -----------------------------

students = [
    {"student_id": 5, "class_id": 1, "student_name": "Jessica Cruz"},
    {"student_id": 6, "class_id": 1, "student_name": "Miles Morales"},
    {"student_id": 7, "class_id": 1, "student_name": "Peter Parker"},
    {"student_id": 8, "class_id": 1, "student_name": "Gwen Stacy"},
]

supabase.table("students").insert(students).execute()


# -----------------------------
# TEMPLATES (WEEKS)
# -----------------------------

templates = [
    {"template_id": 3, "week": 3, "topic": "Linear Equations", "learning_goal": "Solve simple linear equations"},
    {"template_id": 4, "week": 4, "topic": "Negative Numbers", "learning_goal": "Correctly add and subtract negative numbers"},
]

supabase.table("templates").insert(templates).execute()



# -----------------------------
# MISCONCEPTIONS
# -----------------------------

misconceptions = [
    {"mistake_id": 5, "template_id": 3, "title": "Variable moved incorrectly"},
    {"mistake_id": 6, "template_id": 3, "title": "Addition instead of subtraction when isolating variable"},
    {"mistake_id": 7, "template_id": 4, "title": "Negative numbers treated as positive"},
    {"mistake_id": 8, "template_id": 4, "title": "Sign flipped incorrectly"},
]

supabase.table("misconceptions").insert(misconceptions).execute()


# -----------------------------
# QUESTIONS
# -----------------------------

questions = [
    {"question_id": 5, "template_id": 3, "question_text": "Solve: x + 3 = 7"},
    {"question_id": 6, "template_id": 3, "question_text": "Solve: x - 4 = 10"},
    {"question_id": 7, "template_id": 4, "question_text": "Calculate: -3 + 5"},
    {"question_id": 8, "template_id": 4, "question_text": "Calculate: 6 - (-2)"},
]

supabase.table("questions").insert(questions).execute()


# -----------------------------
# ANSWER OPTIONS
# -----------------------------

answer_options = [

    # Q5
    {"question_id": 5, "option_nr": 1, "mistake_id": None, "answer": "x = 4", "is_correct": True},
    {"question_id": 5, "option_nr": 2, "mistake_id": 5, "answer": "x = 10", "is_correct": False},
    {"question_id": 5, "option_nr": 3, "mistake_id": 6, "answer": "x = 3", "is_correct": False},

    # Q6
    {"question_id": 6, "option_nr": 1, "mistake_id": None, "answer": "x = 14", "is_correct": True},
    {"question_id": 6, "option_nr": 2, "mistake_id": 6, "answer": "x = 6", "is_correct": False},
    {"question_id": 6, "option_nr": 3, "mistake_id": 5, "answer": "x = -14", "is_correct": False},

    # Q7
    {"question_id": 7, "option_nr": 1, "mistake_id": None, "answer": "2", "is_correct": True},
    {"question_id": 7, "option_nr": 2, "mistake_id": 7, "answer": "8", "is_correct": False},
    {"question_id": 7, "option_nr": 3, "mistake_id": 8, "answer": "-8", "is_correct": False},

    # Q8
    {"question_id": 8, "option_nr": 1, "mistake_id": None, "answer": "8", "is_correct": True},
    {"question_id": 8, "option_nr": 2, "mistake_id": 7, "answer": "4", "is_correct": False},
    {"question_id": 8, "option_nr": 3, "mistake_id": 8, "answer": "-8", "is_correct": False},
]

supabase.table("answer_options").insert(answer_options).execute()


# -----------------------------
# STUDENT ANSWERS
# -----------------------------

import random

students = [1,2,3,4,5,6,7,8]   # all students
questions = [5,6,7,8]          # only new questions

student_answers = []

for student in students:
    for q in questions:
        option = random.choices(
            [1, 2, 3],
            weights=[0.6, 0.2, 0.2]
        )[0]

        student_answers.append({
            "student_id": student,
            "question_id": q,
            "option_nr": option
        })

supabase.table("student_answers").insert(student_answers).execute()




"""
result = supabase.table("students").select("*").execute()
data = result.data
df_students = pd.DataFrame(data)

print(df_students.head())
print(df_students.info())
"""
def ask_prompt(context, question):
    return f"""
Use only the study notes below.

Notes:
{context}

Question:
{question}

Give a clear student-friendly answer.
"""

def summary_prompt(context):
    return f"""
Summarize these notes in bullet points:

{context}
"""

def quiz_prompt(context):
    return f"""
Create 5 MCQ quiz questions with answers from:

{context}
"""

def exam_prompt(context):
    return f"""
Generate 10 most probable exam questions from:

{context}
"""
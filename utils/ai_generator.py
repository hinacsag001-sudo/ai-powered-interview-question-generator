from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import re

MODEL_NAME = "google/flan-t5-base"

print("Loading AI Model...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

print("AI Model Loaded Successfully!")


def ask_ai(prompt):

    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True,
        max_length=512
    )

    outputs = model.generate(
        **inputs,
        max_new_tokens=80,
        do_sample=True,
        temperature=0.9,
        top_p=0.95,
        top_k=50
    )

    text = tokenizer.decode(outputs[0], skip_special_tokens=True)

    text = re.sub(r'^\d+[\).\-\s]*', '', text).strip()

    return text


def generate_questions(role, skills, experience, difficulty, num_questions):

    num_questions = int(num_questions)

    technical_count = int(num_questions * 0.7)
    behavioral_count = num_questions - technical_count

    questions = set()

    # -------- Technical Questions -------- #

    while len(questions) < technical_count:

        prompt = f"""
Generate ONE UNIQUE technical interview question.

Role: {role}

Skills: {skills}

Experience: {experience}

Difficulty: {difficulty}

Rules:
- Only one question
- No numbering
- No answer
- Make it different from common interview questions
"""

        q = ask_ai(prompt)

        if len(q) > 10:
            questions.add(q)

    technical_questions = list(questions)

    # -------- Behavioral Questions -------- #

    behavior_questions = set()

    while len(behavior_questions) < behavioral_count:

        prompt = f"""
Generate ONE UNIQUE behavioral interview question.

Role: {role}

Experience: {experience}

Difficulty: {difficulty}

Rules:
- Only one question
- No numbering
- No answer
"""

        q = ask_ai(prompt)

        if len(q) > 10:
            behavior_questions.add(q)

    all_questions = technical_questions + list(behavior_questions)

    return all_questions
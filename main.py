from flask import send_file
from utils.pdf_generator import generate_pdf
from utils.database import create_table, save_questions
from utils.ai_generator import generate_questions
from flask import Flask, render_template, request

app = Flask(__name__)

create_table()

@app.route('/')
def home():
    return render_template("index.html")
@app.route("/download")
def download_pdf():

    return send_file(
        "generated_pdfs/interview_questions.pdf",
        as_attachment=True
    )


@app.route('/generate', methods=['POST'])
def generate():

    role = request.form.get("role")
    skills = request.form.get("skills")
    experience = request.form.get("experience")
    difficulty = request.form.get("difficulty")
    num_questions = request.form.get("num_questions")

    questions = generate_questions(
        role,
        skills,
        experience,
        difficulty,
        num_questions
    )
    pdf_path = generate_pdf(
        role,
        skills,
        experience,
        difficulty,
        questions
    )

    return render_template(
        "result.html",
        role=role,
        skills=skills,
        experience=experience,
        difficulty=difficulty,
        num_questions=num_questions,
        questions=questions,
    pdf_path = pdf_path
    )


if __name__ == "__main__":
    app.run(debug=True)
from fpdf import FPDF
import os


def generate_pdf(role, skills, experience, difficulty, questions):

    if not os.path.exists("generated_pdfs"):
        os.makedirs("generated_pdfs")

    pdf = FPDF()

    pdf.add_page()

    pdf.set_auto_page_break(auto=True, margin=15)

    pdf.set_font("Arial", "B", 18)

    pdf.cell(0, 12, "AI Interview Question Report", ln=True, align="C")

    pdf.ln(5)

    pdf.set_font("Arial", "", 12)

    pdf.cell(0, 8, f"Role: {role}", ln=True)

    pdf.cell(0, 8, f"Skills: {skills}", ln=True)

    pdf.cell(0, 8, f"Experience: {experience}", ln=True)

    pdf.cell(0, 8, f"Difficulty: {difficulty}", ln=True)

    pdf.ln(5)

    pdf.set_font("Arial", "B", 14)

    pdf.cell(0, 10, "Interview Questions", ln=True)

    pdf.ln(2)

    pdf.set_font("Arial", "", 12)

    for i, question in enumerate(questions, start=1):
        pdf.multi_cell(0, 8, f"{i}. {question}")
        pdf.ln(1)

    file_path = "generated_pdfs/interview_questions.pdf"

    pdf.output(file_path)

    return file_path
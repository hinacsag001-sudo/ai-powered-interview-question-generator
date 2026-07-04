import sqlite3

DATABASE = "database.db"


def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_connection()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS interview_history(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        role TEXT,

        skills TEXT,

        experience TEXT,

        difficulty TEXT,

        questions TEXT,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """)

    conn.commit()
    conn.close()


def save_questions(role, skills, experience, difficulty, questions):

    conn = get_connection()

    conn.execute("""

    INSERT INTO interview_history
    (role,skills,experience,difficulty,questions)

    VALUES(?,?,?,?,?)

    """, (

        role,
        skills,
        experience,
        difficulty,
        "\n".join(questions)

    ))

    conn.commit()

    conn.close()


def get_history():

    conn = get_connection()

    rows = conn.execute("""

    SELECT *

    FROM interview_history

    ORDER BY id DESC

    """).fetchall()

    conn.close()

    return rows
from flask import Flask, render_template
from database import get_connection
from progress_analyzer import calculate_progress
from recommendations import generate_recommendations

app = Flask(__name__)

@app.route("/")

def dashboard():

    conn = get_connection()
    cur = conn.cursor()

    student_id = 1

    cur.execute("""
        SELECT marks_obtained,total_marks
        FROM assignments
        WHERE student_id=%s
    """,(student_id,))

    assignments = cur.fetchall()

    cur.execute("""
        SELECT score,total_marks
        FROM exams
        WHERE student_id=%s
    """,(student_id,))

    exams = cur.fetchall()

    progress = calculate_progress(assignments, exams)

    recommendations = generate_recommendations(progress)

    cur.close()
    conn.close()

    return render_template(
        "dashboard.html",
        progress=progress,
        recommendations=recommendations
    )

if __name__ == "__main__":
    app.run(debug=True)
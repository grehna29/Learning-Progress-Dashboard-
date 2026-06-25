def calculate_progress(assignments, exams):

    total_assignment_score = 0
    total_assignment_marks = 0

    for a in assignments:
        total_assignment_score += a[0]
        total_assignment_marks += a[1]

    assignment_percentage = (
        total_assignment_score /
        total_assignment_marks * 100
        if total_assignment_marks else 0
    )

    total_exam_score = 0
    total_exam_marks = 0

    for e in exams:
        total_exam_score += e[0]
        total_exam_marks += e[1]

    exam_percentage = (
        total_exam_score /
        total_exam_marks * 100
        if total_exam_marks else 0
    )

    overall_progress = (
        assignment_percentage * 0.4 +
        exam_percentage * 0.6
    )

    return round(overall_progress, 2)
from django.shortcuts import render
from .firebase import db

# ---------------------------
# Add Sample Students
# ---------------------------
def add_students(request):
    students = [
        {"name": "Ana", "score": 85, "subject": "Math", "exam_date": "2026-03-01"},
        {"name": "Ben", "score": 90, "subject": "Science", "exam_date": "2026-03-02"},
        {"name": "Cara", "score": 78, "subject": "English", "exam_date": "2026-03-03"},
    ]

    for student in students:
        db.collection("students").add(student)

    return render(request, "success.html")


# ---------------------------
# View Dashboard (Table + Chart)
# ---------------------------
def student_data(request):
    docs = db.collection("students").stream()

    students = []

    for doc in docs:
        data = doc.to_dict()
        students.append({
            "name": data.get("name"),
            "score": data.get("score"),
            "subject": data.get("subject"),
            "exam_date": data.get("exam_date"),
        })

    context = {
        "students": students
    }

    return render(request, "dashboard.html", context)


# ---------------------------
# Add Student via Form
# ---------------------------
def add_student_form(request):
    if request.method == "POST":
        name = request.POST.get("name")
        score = request.POST.get("score")
        subject = request.POST.get("subject")
        exam_date = request.POST.get("exam_date")

        if name and score:
            db.collection("students").add({
                "name": name,
                "score": int(score),
                "subject": subject,
                "exam_date": exam_date
            })

    return render(request, "add_student.html")
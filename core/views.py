from django.shortcuts import render, get_object_or_404, redirect
from .models import Quiz, Question, Answer, Submission
from django.contrib.auth.decorators import login_required
from django.utils import timezone

def home(request):
    quizzes = Quiz.objects.all()
    return render(request, "core/home.html", {"quizzes": quizzes})
'''++'''
@login_required
def attempt_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = quiz.questions.prefetch_related('answers')

    if request.method == "POST":
        score = 0
        for question in questions:
            selected = request.POST.get(str(question.id))
            if selected:
                answer = Answer.objects.get(id=int(selected))
                if answer.is_correct:
                    score += 1

        submission = Submission.objects.create(
            user=request.user,
            quiz=quiz,
            score=score,
            submitted_at=timezone.now()
        )
        return redirect("result", submission_id=submission.id)

    return render(request, "core/attempt_quiz.html", {"quiz": quiz, "questions": questions})

@login_required
def quiz_result(request, submission_id):
    submission = get_object_or_404(Submission, id=submission_id)
    total_questions = submission.quiz.questions.count()
    percentage = int((submission.score / total_questions) * 100)
    return render(request, "core/result.html", {
        "submission": submission,
        "percentage": percentage,
        "total": total_questions
    })
@login_required
def my_quizzes(request):
    submissions = Submission.objects.filter(user=request.user).select_related('quiz')
    return render(request, "core/my_quizzes.html", {"submissions": submissions})
def events(request):
    events_list = [
        {"title": "Django Workshop", "date": "2025-12-01", "location": "Online", "desc": "Learn Django in one day!"},
        {"title": "Tech Meetup", "date": "2025-12-10", "location": "New York", "desc": "Networking for Python developers."},
    ]
    return render(request, "core/events.html", {"events": events_list})

    @login_required
def attempt_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = quiz.questions.prefetch_related('answers')

    if request.method == "POST":
        score = 0
        for question in questions:
            selected = request.POST.get(str(question.id))
            if selected:
                answer = Answer.objects.get(id=int(selected))
                if answer.is_correct:
                    score += 1

        submission = Submission.objects.create(
            user=request.user,
            quiz=quiz,
            score=score
        )
        return redirect("result", submission_id=submission.id)

    return render(request, "core/attempt_quiz.html", {
        "quiz": quiz,
        "questions": questions
    })


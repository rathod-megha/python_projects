from django.shortcuts import render, get_object_or_404, redirect
#from django.shortcuts import render, get_object_or_404
from .models import Quiz, Question, Answer, UserSubmission, UserAnswer
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.http import HttpResponseForbidden
from django.contrib import messages

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("home")  # replace with your homepage
        else:
            messages.error(request, "Invalid username or password")
    return render(request, "quiz/login.html")

def home(request):
    quizzes = Quiz.objects.all()
    return render(request, 'quiz/quiz_list.html', {'quizzes': quizzes})
'''
@login_required
def quiz_detail(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = quiz.questions.prefetch_related('answers').all()

    if request.method == 'POST':
        submission = UserSubmission.objects.create(quiz=quiz, user=request.user)
        score = 0
        for question in questions:
            selected_answer_id = request.POST.get(str(question.id))
            if selected_answer_id:
                answer = Answer.objects.get(id=selected_answer_id)
                is_correct = answer.is_correct
                UserAnswer.objects.create(
                    submission=submission,
                    question=question,
                    answer=answer,
                    is_correct=is_correct
                )
                if is_correct:
                    score += 1
        submission.score = score
        submission.save()
        return redirect('quiz_result', submission_id=submission.id)

    return render(request, 'quiz/quiz_detail.html', {'quiz': quiz, 'questions': questions})'''
@login_required
def my_quizzes(request):
    submissions = UserSubmission.objects.filter(user_name=request.user.username).select_related('quiz').order_by('-submitted_at')
    return render(request, 'quiz/my_quizzes.html', {'submissions': submissions})

@login_required
def dashboard(request):
    quizzes = Quiz.objects.all().order_by('-created_at')
    return render(request, 'quiz/dashboard.html', {'quizzes': quizzes})


@login_required
def add_quiz(request):
    if not request.user.is_staff:
        return HttpResponseForbidden("Only staff can add quizzes.")
    if request.method == 'POST':
        form = QuizForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Quiz added successfully!")
            return redirect('dashboard')
    else:
        form = QuizForm()
    return render(request, 'quiz/add_quiz.html', {'form': form})


@login_required
def add_question(request, quiz_id):
    if not request.user.is_staff:
        return HttpResponseForbidden("Only staff can add questions.")
    quiz = get_object_or_404(Quiz, id=quiz_id)
    if request.method == 'POST':
        q_form = QuestionForm(request.POST)
        if q_form.is_valid():
            question = q_form.save(commit=False)
            question.quiz = quiz
            question.save()
            # Optional: add 2 answers after question creation
            messages.success(request, "Question added successfully!")
            return redirect('dashboard')
    else:
        q_form = QuestionForm()
    return render(request, 'quiz/add_question.html', {'quiz': quiz, 'q_form': q_form})


def signup_view(request):
    # Placeholder logic — replace with your actual signup handling
    return render(request, 'quiz/signup.html')
# --- Signup View ---
def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'auth/signup.html', {'form': form})

def signup_view(request):
    # Placeholder logic — replace with your actual signup handling
    return render(request, 'quiz/signup.html')

def add_question(request, quiz_id):
    # Replace with actual logic later
    context = {'quiz_id': quiz_id}
    return render(request, 'quiz/add_question.html', context)
def add_quiz(request):
    # Example: minimal view
    context = {}
    return render(request, 'quiz/add_quiz.html', context)
def dashboard(request):
    # You can pass any context data you need here
    context = {}
    return render(request, 'quiz/dashboard.html', context)

def my_quizzes(request):
    quizzes = Quiz.objects.all()  # Or filter by user if you have auth
    return render(request, 'quiz/my_quizzes.html', {'quizzes': quizzes})

def quiz_list(request):
    quizzes = Quiz.objects.all()
    return render(request, 'quiz/quiz_list.html', {'quizzes': quizzes})

'''def quiz_detail(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = quiz.questions.prefetch_related('answers').all()
    if request.method == 'POST':
        username = request.POST.get('username')
'''
'''
def quiz_list(request):
    quizzes = Quiz.objects.all()
   return render(request, 'quiz/quiz_list.html', {'quizzes': quizzes})

def quiz_detail(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = quiz.questions.prefetch_related('answers').all()
    if request.method == 'POST':
        username = request.POST.get('username')
        submission = UserSubmission.objects.create(quiz=quiz, user_name=username)

        score = 0
        for question in questions:
            selected_answer_id = request.POST.get(str(question.id))
            if selected_answer_id:
                answer = Answer.objects.get(id=selected_answer_id)
                is_correct = answer.is_correct
                UserAnswer.objects.create(
                    submission=submission,
                    question=question,
                    answer=answer,
                    is_correct=is_correct
                )
                if is_correct:
                    score += 1
        submission.score = score
        submission.save()
        return redirect('quiz_result', submission_id=submission.id)

    return render(request, 'quiz/quiz_detail.html', {'quiz': quiz, 'questions': questions})
'''
'''def quiz_detail(request, quiz_id):
    quiz = get_object_or_404(Quiz, pk=quiz_id)
    questions = quiz.question_set.all()  # Make sure to pass questions if your template loops over them
    return render(request, "quiz/quiz_detail.html", {"quiz": quiz, "questions": questions})'''
'''
def quiz_detail(request, quiz_id):
    quiz = get_object_or_404(Quiz, pk=quiz_id)
    questions = quiz.questions.all()  # <-- use the related_name

    return render(request, "quiz/quiz_detail.html", {
        "quiz": quiz,
        "questions": questions
    })
from django.shortcuts import redirect'''

def quiz_detail(request, quiz_id):
    quiz = get_object_or_404(Quiz, pk=quiz_id)
    questions = quiz.questions.all()

    if request.method == 'POST':
        username = request.POST.get('username')
        submission = UserSubmission.objects.create(quiz=quiz, user_name=username)

        score = 0
        for question in questions:
            selected_answer_id = request.POST.get(str(question.id))
            if selected_answer_id:
                answer = Answer.objects.get(id=selected_answer_id)
                is_correct = answer.is_correct
                UserAnswer.objects.create(
                    submission=submission,
                    question=question,
                    answer=answer,
                    is_correct=is_correct
                )
                if is_correct:
                    score += 1

        submission.score = score
        submission.save()
        # ✅ Redirect to result page with actual ID
        return redirect('quiz_result', submission_id=submission.id)

    return render(request, "quiz/quiz_detail.html", {"quiz": quiz, "questions": questions})

def quiz_result(request, submission_id):
    submission = get_object_or_404(UserSubmission, id=submission_id)
    total_questions = submission.quiz.questions.count()
    return render(request, 'quiz/quiz_result.html', {
        'submission': submission,
        'total': total_questions
    })

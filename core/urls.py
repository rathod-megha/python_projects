"""
URL configuration for core project.
"""

from django.contrib import admin
from django.urls import path, include 
from django.contrib.auth import views as auth_views
from quiz import views as quiz_views
from events import views as event_views

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),

    # Auth
    path('login/', auth_views.LoginView.as_view(template_name='quiz/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('signup/', quiz_views.signup_view, name='signup'),

    # Home / Quiz List
    path('', quiz_views.quiz_list, name='home'),

    # Quiz URLs
    path('quiz/<int:quiz_id>/', quiz_views.quiz_detail, name='quiz_detail'),
    path('result/<int:submission_id>/', quiz_views.quiz_result, name='quiz_result'),
    path('my-quizzes/', quiz_views.my_quizzes, name='my_quizzes'),

    # Dashboard (staff only)
    path('dashboard/', quiz_views.dashboard, name='dashboard'),
    path('dashboard/add-quiz/', quiz_views.add_quiz, name='add_quiz'),
    path('dashboard/add-question/<int:quiz_id>/', quiz_views.add_question, name='add_question'),

    # Events
    path('events/', event_views.event_list, name='events'),
   # path('events/', include('events.urls')),

   # path('admin/', admin.site.urls),  # ✅ Only once
   # path('events/', include('events.urls')),
]  # path('custom_admin/', include('my_admin.urls', namespace='my_admin')),



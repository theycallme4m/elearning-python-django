from django.urls import path
from . import views

app_name = 'courses'

urlpatterns = [
    path('', views.home, name='home'),
    path('cours/', views.course_list, name='course_list'),
    path('cours/<slug:course_slug>/', views.course_detail, name='course_detail'),
    path('cours/<slug:course_slug>/inscription/', views.enroll_course, name='enroll'),
    path('cours/<slug:course_slug>/<slug:lesson_slug>/', views.lesson_detail, name='lesson_detail'),
    path('cours/<slug:course_slug>/<slug:lesson_slug>/complete/', views.complete_lesson, name='complete_lesson'),
    path('cours/<slug:course_slug>/<slug:lesson_slug>/evaluation/', views.take_quiz, name='take_quiz'),
    path('cours/<slug:course_slug>/<slug:lesson_slug>/resultat/', views.quiz_result, name='quiz_result'),
    path('tableau-de-bord/', views.dashboard, name='dashboard'),
    path('a-propos/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]

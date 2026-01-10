from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Q
from django.utils import timezone
from .models import Course, Lesson, Enrollment, Quiz, QuizAttempt, UserProgress, Question, Answer
from .forms import QuizForm


def home(request):
    """Page d'accueil"""
    courses = Course.objects.filter(is_active=True).order_by('order')[:4]
    return render(request, 'courses/home.html', {'courses': courses})


def course_list(request):
    """Liste de tous les cours"""
    courses = Course.objects.filter(is_active=True).annotate(
        lesson_count=Count('lessons')
    ).order_by('order')
    
    # Vérifier les inscriptions pour chaque cours
    if request.user.is_authenticated:
        enrolled_courses = Enrollment.objects.filter(user=request.user).values_list('course_id', flat=True)
        for course in courses:
            course.is_enrolled = course.id in enrolled_courses
    else:
        for course in courses:
            course.is_enrolled = False
    
    return render(request, 'courses/course_list.html', {'courses': courses})


@login_required
def enroll_course(request, course_slug):
    """Inscription à un cours"""
    course = get_object_or_404(Course, slug=course_slug, is_active=True)
    
    enrollment, created = Enrollment.objects.get_or_create(
        user=request.user,
        course=course
    )
    
    if created:
        messages.success(request, f'Vous êtes maintenant inscrit au cours "{course.title}"')
    else:
        messages.info(request, f'Vous êtes déjà inscrit au cours "{course.title}"')
    
    return redirect('courses:course_detail', course_slug=course_slug)


@login_required
def course_detail(request, course_slug):
    """Détails d'un cours avec ses leçons"""
    course = get_object_or_404(Course, slug=course_slug, is_active=True)
    lessons = course.lessons.all().order_by('order')
    
    # Vérifier l'inscription
    enrollment = Enrollment.objects.filter(user=request.user, course=course).first()
    is_enrolled = enrollment is not None
    
    # Progression
    completed_lessons = []
    if is_enrolled:
        completed_progress = UserProgress.objects.filter(
            user=request.user,
            lesson__course=course,
            completed=True
        ).values_list('lesson_id', flat=True)
        completed_lessons = list(completed_progress)
    
    context = {
        'course': course,
        'lessons': lessons,
        'is_enrolled': is_enrolled,
        'enrollment': enrollment,
        'completed_lessons': completed_lessons,
    }
    return render(request, 'courses/course_detail.html', context)


@login_required
def lesson_detail(request, course_slug, lesson_slug):
    """Détails d'une leçon"""
    course = get_object_or_404(Course, slug=course_slug, is_active=True)
    lesson = get_object_or_404(Lesson, course=course, slug=lesson_slug)
    
    # Vérifier l'inscription
    enrollment = Enrollment.objects.filter(user=request.user, course=course).first()
    if not enrollment:
        messages.warning(request, 'Vous devez vous inscrire au cours pour accéder aux leçons.')
        return redirect('courses:course_detail', course_slug=course_slug)
    
    # Récupérer toutes les leçons du cours pour la navigation
    lessons = course.lessons.all().order_by('order')
    lesson_list = list(lessons)
    
    try:
        current_index = lesson_list.index(lesson)
        previous_lesson = lesson_list[current_index - 1] if current_index > 0 else None
        next_lesson = lesson_list[current_index + 1] if current_index < len(lesson_list) - 1 else None
    except ValueError:
        previous_lesson = None
        next_lesson = None
    
    # Vérifier si la leçon est complétée
    progress, created = UserProgress.objects.get_or_create(
        user=request.user,
        lesson=lesson
    )
    
    # Vérifier s'il y a un quiz pour cette leçon
    quiz = None
    try:
        quiz = lesson.quiz
    except Quiz.DoesNotExist:
        pass
    
    context = {
        'course': course,
        'lesson': lesson,
        'progress': progress,
        'previous_lesson': previous_lesson,
        'next_lesson': next_lesson,
        'quiz': quiz,
    }
    return render(request, 'courses/lesson_detail.html', context)


@login_required
def complete_lesson(request, course_slug, lesson_slug):
    """Marquer une leçon comme complétée"""
    course = get_object_or_404(Course, slug=course_slug, is_active=True)
    lesson = get_object_or_404(Lesson, course=course, slug=lesson_slug)
    
    # Vérifier l'inscription
    enrollment = Enrollment.objects.filter(user=request.user, course=course).first()
    if not enrollment:
        messages.error(request, 'Vous devez vous inscrire au cours.')
        return redirect('courses:course_detail', course_slug=course_slug)
    
    progress, created = UserProgress.objects.get_or_create(
        user=request.user,
        lesson=lesson
    )
    
    if not progress.completed:
        progress.completed = True
        progress.completed_at = timezone.now()
        progress.save()
        messages.success(request, f'Leçon "{lesson.title}" marquée comme complétée!')
    
    return redirect('courses:lesson_detail', course_slug=course_slug, lesson_slug=lesson_slug)


@login_required
def take_quiz(request, course_slug, lesson_slug):
    """Passer une évaluation"""
    course = get_object_or_404(Course, slug=course_slug, is_active=True)
    lesson = get_object_or_404(Lesson, course=course, slug=lesson_slug)
    
    # Vérifier l'inscription
    enrollment = Enrollment.objects.filter(user=request.user, course=course).first()
    if not enrollment:
        messages.warning(request, 'Vous devez vous inscrire au cours.')
        return redirect('courses:course_detail', course_slug=course_slug)
    
    # Vérifier s'il y a un quiz
    try:
        quiz = lesson.quiz
    except Quiz.DoesNotExist:
        messages.info(request, "Il n'y a pas d'évaluation pour cette leçon.")
        return redirect('courses:lesson_detail', course_slug=course_slug, lesson_slug=lesson_slug)
    
    if request.method == 'POST':
        form = QuizForm(quiz, request.POST)
        if form.is_valid():
            # Calculer le score
            score = form.calculate_score()
            passed = score >= quiz.passing_score
            
            # Enregistrer la tentative
            QuizAttempt.objects.create(
                user=request.user,
                quiz=quiz,
                score=score,
                passed=passed
            )
            
            if passed:
                messages.success(request, f'Félicitations! Vous avez réussi avec un score de {score:.1f}%')
            else:
                messages.warning(request, f'Score: {score:.1f}%. Score minimum requis: {quiz.passing_score}%')
            
            return redirect('courses:quiz_result', course_slug=course_slug, lesson_slug=lesson_slug)
    else:
        form = QuizForm(quiz)
    
    context = {
        'course': course,
        'lesson': lesson,
        'quiz': quiz,
        'form': form,
    }
    return render(request, 'courses/take_quiz.html', context)


@login_required
def quiz_result(request, course_slug, lesson_slug):
    """Résultat de la dernière tentative de quiz"""
    course = get_object_or_404(Course, slug=course_slug, is_active=True)
    lesson = get_object_or_404(Lesson, course=course, slug=lesson_slug)
    
    try:
        quiz = lesson.quiz
    except Quiz.DoesNotExist:
        messages.info(request, "Il n'y a pas d'évaluation pour cette leçon.")
        return redirect('courses:lesson_detail', course_slug=course_slug, lesson_slug=lesson_slug)
    
    # Récupérer la dernière tentative
    last_attempt = QuizAttempt.objects.filter(
        user=request.user,
        quiz=quiz
    ).order_by('-attempted_at').first()
    
    if not last_attempt:
        return redirect('courses:take_quiz', course_slug=course_slug, lesson_slug=lesson_slug)
    
    context = {
        'course': course,
        'lesson': lesson,
        'quiz': quiz,
        'attempt': last_attempt,
    }
    return render(request, 'courses/quiz_result.html', context)


@login_required
def dashboard(request):
    """Tableau de bord de l'utilisateur"""
    enrollments = Enrollment.objects.filter(user=request.user).select_related('course')
    
    # Statistiques
    total_courses = enrollments.count()
    completed_courses = enrollments.filter(completed=True).count()
    total_lessons_completed = UserProgress.objects.filter(user=request.user, completed=True).count()
    total_quizzes_passed = QuizAttempt.objects.filter(user=request.user, passed=True).count()
    
    # Dernières activités
    recent_progress = UserProgress.objects.filter(
        user=request.user,
        completed=True
    ).select_related('lesson', 'lesson__course').order_by('-completed_at')[:5]
    
    recent_quiz_attempts = QuizAttempt.objects.filter(
        user=request.user
    ).select_related('quiz', 'quiz__lesson', 'quiz__lesson__course').order_by('-attempted_at')[:5]
    
    context = {
        'enrollments': enrollments,
        'total_courses': total_courses,
        'completed_courses': completed_courses,
        'total_lessons_completed': total_lessons_completed,
        'total_quizzes_passed': total_quizzes_passed,
        'recent_progress': recent_progress,
        'recent_quiz_attempts': recent_quiz_attempts,
    }
    return render(request, 'courses/dashboard.html', context)


def about(request):
    """Page À propos"""
    return render(request, 'courses/about.html')


def contact(request):
    """Page Contact"""
    if request.method == 'POST':
        messages.success(request, 'Merci pour votre message! Nous vous répondrons bientôt.')
        return redirect('courses:contact')
    return render(request, 'courses/contact.html')

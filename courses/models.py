from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator


class Course(models.Model):
    """Modèle pour les cours"""
    title = models.CharField(max_length=200, verbose_name="Titre")
    slug = models.SlugField(unique=True, verbose_name="Slug")
    description = models.TextField(verbose_name="Description")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Date de mise à jour")
    is_active = models.BooleanField(default=True, verbose_name="Actif")
    order = models.IntegerField(default=0, verbose_name="Ordre d'affichage")
    
    class Meta:
        verbose_name = "Cours"
        verbose_name_plural = "Cours"
        ordering = ['order', 'created_at']
    
    def __str__(self):
        return self.title


class Lesson(models.Model):
    """Modèle pour les leçons"""
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons', verbose_name="Cours")
    title = models.CharField(max_length=200, verbose_name="Titre")
    slug = models.SlugField(verbose_name="Slug")
    content = models.TextField(verbose_name="Contenu")
    code_example = models.TextField(blank=True, verbose_name="Exemple de code")
    order = models.IntegerField(default=0, verbose_name="Ordre d'affichage")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Date de mise à jour")
    
    class Meta:
        verbose_name = "Leçon"
        verbose_name_plural = "Leçons"
        ordering = ['order', 'created_at']
        unique_together = ['course', 'slug']
    
    def __str__(self):
        return f"{self.course.title} - {self.title}"


class Enrollment(models.Model):
    """Modèle pour les inscriptions aux cours"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='enrollments', verbose_name="Utilisateur")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments', verbose_name="Cours")
    enrolled_at = models.DateTimeField(auto_now_add=True, verbose_name="Date d'inscription")
    completed = models.BooleanField(default=False, verbose_name="Terminé")
    completed_at = models.DateTimeField(null=True, blank=True, verbose_name="Date de complétion")
    
    class Meta:
        verbose_name = "Inscription"
        verbose_name_plural = "Inscriptions"
        unique_together = ['user', 'course']
    
    def __str__(self):
        return f"{self.user.username} - {self.course.title}"


class Quiz(models.Model):
    """Modèle pour les évaluations/quiz"""
    lesson = models.OneToOneField(Lesson, on_delete=models.CASCADE, related_name='quiz', verbose_name="Leçon")
    title = models.CharField(max_length=200, verbose_name="Titre")
    description = models.TextField(blank=True, verbose_name="Description")
    passing_score = models.IntegerField(default=70, validators=[MinValueValidator(0), MaxValueValidator(100)], verbose_name="Score de réussite (%)")
    
    class Meta:
        verbose_name = "Évaluation"
        verbose_name_plural = "Évaluations"
    
    def __str__(self):
        return f"{self.lesson.title} - {self.title}"


class Question(models.Model):
    """Modèle pour les questions de quiz"""
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='questions', verbose_name="Évaluation")
    text = models.TextField(verbose_name="Question")
    order = models.IntegerField(default=0, verbose_name="Ordre d'affichage")
    
    class Meta:
        verbose_name = "Question"
        verbose_name_plural = "Questions"
        ordering = ['order']
    
    def __str__(self):
        return f"{self.quiz.title} - {self.text[:50]}..."


class Answer(models.Model):
    """Modèle pour les réponses aux questions"""
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='answers', verbose_name="Question")
    text = models.CharField(max_length=500, verbose_name="Réponse")
    is_correct = models.BooleanField(default=False, verbose_name="Correcte")
    
    class Meta:
        verbose_name = "Réponse"
        verbose_name_plural = "Réponses"
    
    def __str__(self):
        return f"{self.question.text[:30]}... - {self.text}"


class UserProgress(models.Model):
    """Modèle pour suivre la progression de l'utilisateur"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='progress', verbose_name="Utilisateur")
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='user_progress', verbose_name="Leçon")
    completed = models.BooleanField(default=False, verbose_name="Complétée")
    completed_at = models.DateTimeField(null=True, blank=True, verbose_name="Date de complétion")
    
    class Meta:
        verbose_name = "Progression"
        verbose_name_plural = "Progressions"
        unique_together = ['user', 'lesson']
    
    def __str__(self):
        return f"{self.user.username} - {self.lesson.title}"


class QuizAttempt(models.Model):
    """Modèle pour les tentatives de quiz"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='quiz_attempts', verbose_name="Utilisateur")
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='attempts', verbose_name="Évaluation")
    score = models.FloatField(verbose_name="Score")
    passed = models.BooleanField(verbose_name="Réussi")
    attempted_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de tentative")
    
    class Meta:
        verbose_name = "Tentative de quiz"
        verbose_name_plural = "Tentatives de quiz"
        ordering = ['-attempted_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.quiz.title} - {self.score}%"

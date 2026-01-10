from django import forms
from .models import Quiz, Question


class QuizForm(forms.Form):
    """Formulaire dynamique pour les quiz"""
    
    def __init__(self, quiz, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.quiz = quiz
        questions = quiz.questions.all().order_by('order')
        
        for question in questions:
            answers = question.answers.all()
            choices = [(answer.id, answer.text) for answer in answers]
            
            field_name = f'question_{question.id}'
            self.fields[field_name] = forms.ChoiceField(
                label=question.text,
                choices=choices,
                widget=forms.RadioSelect,
                required=True
            )
    
    def calculate_score(self):
        """Calculer le score en pourcentage"""
        if not self.is_valid():
            return 0
        
        total_questions = self.quiz.questions.count()
        if total_questions == 0:
            return 0
        
        correct_answers = 0
        
        for question in self.quiz.questions.all():
            field_name = f'question_{question.id}'
            selected_answer_id = int(self.cleaned_data.get(field_name, 0))
            
            try:
                selected_answer = question.answers.get(id=selected_answer_id)
                if selected_answer.is_correct:
                    correct_answers += 1
            except:
                pass
        
        score = (correct_answers / total_questions) * 100
        return score

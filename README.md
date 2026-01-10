# Plateforme E-Learning Python

Une plateforme d'apprentissage en ligne pour apprendre les bases du langage Python, développée avec Django.

## Fonctionnalités

- ✅ **Inscription / Connexion** : Système d'authentification complet
- ✅ **Inscription à un module** : Les utilisateurs peuvent s'inscrire aux cours
- ✅ **Suivre les cours** : Accès aux leçons avec contenu et exemples de code
- ✅ **Passer des évaluations** : Quiz interactifs pour tester les connaissances
- ✅ **Suivi de progression** : Dashboard utilisateur avec statistiques
- ✅ **Administration** : Interface d'administration Django pour gérer les cours

## Structure du projet

```
elearning2/
├── accounts/          # Application pour l'authentification
├── courses/           # Application principale pour les cours
├── elearning_project/ # Configuration du projet Django
├── templates/         # Templates HTML
└── manage.py          # Script de gestion Django
```

## Installation

1. Assurez-vous d'avoir Python 3.8+ installé

2. Créez et activez un environnement virtuel (recommandé) :
```bash
# Windows PowerShell
python -m venv venv
.\venv\Scripts\Activate.ps1

# Windows CMD
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

3. Installez les dépendances :
```bash
pip install -r requirements.txt
```

4. Créez les migrations et appliquez-les :
```bash
python manage.py makemigrations
python manage.py migrate
```

5. Créez un superutilisateur pour accéder à l'administration :
```bash
python manage.py createsuperuser
```

6. (Optionnel) Chargez les données de démonstration :
```bash
python manage.py load_demo_data --clear
```
Cette commande crée 4 cours sur Python (Variables, Conditions, Boucles, Fonctions) avec des leçons et des quiz.

7. Lancez le serveur de développement :
```bash
python manage.py runserver
```

8. Accédez à :
   - Site web : http://127.0.0.1:8000/
   - Administration : http://127.0.0.1:8000/admin/

## Pages disponibles

- **Accueil** (`/`) : Présentation de la plateforme
- **Liste des cours** (`/cours/`) : Tous les cours disponibles
- **Détail d'un cours** (`/cours/<slug>/`) : Vue d'un cours avec ses leçons
- **Leçon** (`/cours/<course_slug>/<lesson_slug>/`) : Contenu d'une leçon
- **Évaluation** (`/cours/<course_slug>/<lesson_slug>/evaluation/`) : Quiz d'une leçon
- **Tableau de bord** (`/tableau-de-bord/`) : Dashboard utilisateur
- **À propos** (`/a-propos/`) : Informations sur la plateforme
- **Contact** (`/contact/`) : Formulaire de contact
- **Inscription** (`/compte/inscription/`) : Création de compte
- **Connexion** (`/compte/connexion/`) : Connexion utilisateur

## Contenu par défaut

Après la création du superutilisateur, vous pouvez accéder à l'administration Django pour créer des cours. Les cours suggérés pour apprendre Python sont :

1. **Variables** : Introduction aux variables en Python
2. **Conditions** : Utilisation des structures conditionnelles (if, elif, else)
3. **Boucles** : Boucles for et while
4. **Fonctions** : Création et utilisation de fonctions

## Structure des modèles

- **Course** : Cours (titre, description, slug)
- **Lesson** : Leçons d'un cours (contenu, exemple de code)
- **Enrollment** : Inscriptions des utilisateurs aux cours
- **Quiz** : Évaluations liées aux leçons
- **Question** : Questions d'un quiz
- **Answer** : Réponses aux questions
- **UserProgress** : Progression de l'utilisateur sur les leçons
- **QuizAttempt** : Tentatives de quiz avec scores

## Configuration

Le projet est configuré avec :
- Langue : Français (fr-fr)
- Fuseau horaire : Europe/Paris
- Base de données : SQLite (par défaut)
- Fichiers statiques et médias configurés

## Développement

Pour contribuer au projet :
1. Forkez le projet
2. Créez une branche pour votre fonctionnalité
3. Commitez vos changements
4. Poussez vers la branche
5. Ouvrez une Pull Request

## Licence

Ce projet est un exemple éducatif développé pour l'apprentissage de Django.

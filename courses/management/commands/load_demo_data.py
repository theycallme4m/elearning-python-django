from django.core.management.base import BaseCommand
from courses.models import Course, Lesson, Quiz, Question, Answer


class Command(BaseCommand):
    help = 'Charge les données de démonstration dans la base de données'

    def add_arguments(self, parser):
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Supprimer les données existantes avant de charger',
        )

    def handle(self, *args, **options):
        if options['clear']:
            self.stdout.write('Suppression des données existantes...')
            Course.objects.all().delete()
            self.stdout.write(self.style.SUCCESS('Données supprimées'))

        self.stdout.write('Création des données de démonstration...')

        # 1. Cours sur les Variables
        course_variables = Course.objects.create(
            title="Variables en Python",
            slug="variables",
            description="Apprenez à utiliser les variables en Python. Découvrez comment déclarer, assigner et utiliser des variables de différents types (nombres, chaînes de caractères, booléens).",
            order=1,
            is_active=True
        )

        lesson1 = Lesson.objects.create(
            course=course_variables,
            title="Introduction aux variables",
            slug="introduction-aux-variables",
            content="""Les variables en Python sont des emplacements en mémoire qui stockent des valeurs.

Une variable est créée simplement en lui assignant une valeur :
x = 10
nom = "Python"

Python est un langage à typage dynamique, ce qui signifie que vous n'avez pas besoin de déclarer le type de variable avant de l'utiliser. Le type est automatiquement déterminé par la valeur assignée.

Les règles pour nommer les variables :
- Les noms doivent commencer par une lettre ou un underscore
- Les noms ne peuvent contenir que des lettres, chiffres et underscores
- Les noms sont sensibles à la casse (age et Age sont différents)
- Ne peuvent pas être des mots-clés Python (if, for, while, etc.)""",
            code_example="""# Déclaration de variables
nombre = 42
texte = "Bonjour Python"
decimal = 3.14
est_vrai = True

# Affichage des variables
print(nombre)
print(texte)
print(decimal)
print(est_vrai)

# Réassignation
nombre = 100
print(nombre)  # Affiche 100""",
            order=1
        )

        lesson2 = Lesson.objects.create(
            course=course_variables,
            title="Types de données",
            slug="types-de-donnees",
            content="""Python supporte plusieurs types de données :

1. **Nombres entiers (int)** : nombres sans décimales (ex: 10, -5, 0)
2. **Nombres à virgule flottante (float)** : nombres avec décimales (ex: 3.14, -0.5)
3. **Chaînes de caractères (str)** : texte entre guillemets (ex: "Bonjour", 'Python')
4. **Booléens (bool)** : True ou False
5. **Listes (list)** : collections ordonnées d'éléments
6. **Dictionnaires (dict)** : collections de paires clé-valeur

La fonction type() permet de connaître le type d'une variable.""",
            code_example="""# Différents types de données
entier = 42
decimal = 3.14
texte = "Python"
booleen = True
liste = [1, 2, 3]
dictionnaire = {"nom": "Python", "version": 3}

# Vérifier le type
print(type(entier))      # <class 'int'>
print(type(decimal))     # <class 'float'>
print(type(texte))       # <class 'str'>
print(type(booleen))     # <class 'bool'>
print(type(liste))       # <class 'list'>
print(type(dictionnaire)) # <class 'dict'>""",
            order=2
        )

        quiz_variables = Quiz.objects.create(
            lesson=lesson2,
            title="Quiz sur les variables",
            description="Testez vos connaissances sur les variables en Python",
            passing_score=70
        )

        q1 = Question.objects.create(
            quiz=quiz_variables,
            text="Comment déclare-t-on une variable en Python ?",
            order=1
        )
        Answer.objects.create(question=q1, text="var nom;", is_correct=False)
        Answer.objects.create(question=q1, text="nom = valeur", is_correct=True)
        Answer.objects.create(question=q1, text="String nom;", is_correct=False)
        Answer.objects.create(question=q1, text="declare nom", is_correct=False)

        q2 = Question.objects.create(
            quiz=quiz_variables,
            text="Quel est le résultat de : x = 5 puis x = x + 3 puis print(x) ?",
            order=2
        )
        Answer.objects.create(question=q2, text="5", is_correct=False)
        Answer.objects.create(question=q2, text="8", is_correct=True)
        Answer.objects.create(question=q2, text="Erreur", is_correct=False)
        Answer.objects.create(question=q2, text="53", is_correct=False)

        q3 = Question.objects.create(
            quiz=quiz_variables,
            text="La fonction type() permet de :",
            order=3
        )
        Answer.objects.create(question=q3, text="Créer un nouveau type", is_correct=False)
        Answer.objects.create(question=q3, text="Convertir un type", is_correct=False)
        Answer.objects.create(question=q3, text="Connaître le type d'une variable", is_correct=True)
        Answer.objects.create(question=q3, text="Supprimer une variable", is_correct=False)

        # 2. Cours sur les Conditions
        course_conditions = Course.objects.create(
            title="Conditions en Python",
            slug="conditions",
            description="Maîtrisez les structures conditionnelles en Python (if, elif, else). Apprenez à créer des branches logiques dans vos programmes.",
            order=2,
            is_active=True
        )

        lesson3 = Lesson.objects.create(
            course=course_conditions,
            title="La structure if",
            slug="structure-if",
            content="""La structure conditionnelle if permet d'exécuter du code seulement si une condition est vraie.

Syntaxe de base :
if condition:
    # code à exécuter si la condition est vraie

La condition doit être une expression qui évalue à True ou False.
L'indentation (espaces ou tabulations) est cruciale en Python pour définir les blocs de code.""",
            code_example="""# Exemple simple
age = 18

if age >= 18:
    print("Vous êtes majeur")

# Comparaison de nombres
x = 10
if x > 5:
    print("x est supérieur à 5")

# Comparaison de chaînes
nom = "Python"
if nom == "Python":
    print("C'est bien Python !")""",
            order=1
        )

        lesson4 = Lesson.objects.create(
            course=course_conditions,
            title="if, elif et else",
            slug="if-elif-else",
            content="""Vous pouvez créer plusieurs branches avec elif et else :

- if : première condition à vérifier
- elif : conditions alternatives (peut être répété plusieurs fois)
- else : cas par défaut si aucune condition n'est vraie

Une seule branche sera exécutée : la première dont la condition est vraie.""",
            code_example="""# Exemple avec if, elif, else
note = 85

if note >= 90:
    print("Excellent !")
elif note >= 75:
    print("Très bien !")
elif note >= 60:
    print("Bien")
else:
    print("Peut mieux faire")

# Autre exemple
temperature = 25

if temperature > 30:
    print("Il fait chaud")
elif temperature > 20:
    print("Il fait doux")
else:
    print("Il fait froid")""",
            order=2
        )

        quiz_conditions = Quiz.objects.create(
            lesson=lesson4,
            title="Quiz sur les conditions",
            description="Testez vos connaissances sur les structures conditionnelles",
            passing_score=70
        )

        q4 = Question.objects.create(
            quiz=quiz_conditions,
            text="Combien de blocs elif peut-on avoir dans une structure if ?",
            order=1
        )
        Answer.objects.create(question=q4, text="Un seul", is_correct=False)
        Answer.objects.create(question=q4, text="Autant que nécessaire", is_correct=True)
        Answer.objects.create(question=q4, text="Deux maximum", is_correct=False)
        Answer.objects.create(question=q4, text="Aucun", is_correct=False)

        q5 = Question.objects.create(
            quiz=quiz_conditions,
            text="Quel est le résultat de : x=10; if x>5: print('A') else: print('B')",
            order=2
        )
        Answer.objects.create(question=q5, text="A", is_correct=True)
        Answer.objects.create(question=q5, text="B", is_correct=False)
        Answer.objects.create(question=q5, text="AB", is_correct=False)
        Answer.objects.create(question=q5, text="Erreur", is_correct=False)

        # 3. Cours sur les Boucles
        course_boucles = Course.objects.create(
            title="Boucles en Python",
            slug="boucles",
            description="Apprenez à utiliser les boucles for et while pour répéter des actions. Maîtrisez l'itération sur des listes et autres structures de données.",
            order=3,
            is_active=True
        )

        lesson5 = Lesson.objects.create(
            course=course_boucles,
            title="La boucle for",
            slug="boucle-for",
            content="""La boucle for permet de répéter un bloc de code pour chaque élément d'une séquence (liste, chaîne, etc.).

Syntaxe :
for element in sequence:
    # code à exécuter pour chaque élément

La variable element prend successivement chaque valeur de la séquence.
La fonction range() est très utile pour générer des séquences de nombres.""",
            code_example="""# Parcourir une liste
fruits = ["pomme", "banane", "orange"]
for fruit in fruits:
    print(fruit)

# Parcourir une chaîne
mot = "Python"
for lettre in mot:
    print(lettre)

# Utiliser range()
for i in range(5):
    print(i)  # Affiche 0, 1, 2, 3, 4

# range avec début et fin
for i in range(2, 6):
    print(i)  # Affiche 2, 3, 4, 5

# range avec pas
for i in range(0, 10, 2):
    print(i)  # Affiche 0, 2, 4, 6, 8""",
            order=1
        )

        lesson6 = Lesson.objects.create(
            course=course_boucles,
            title="La boucle while",
            slug="boucle-while",
            content="""La boucle while répète un bloc de code tant qu'une condition est vraie.

Syntaxe :
while condition:
    # code à exécuter

⚠️ Attention : il faut s'assurer que la condition devienne False à un moment donné, sinon vous aurez une boucle infinie !

Les mots-clés break (sortir de la boucle) et continue (passer à l'itération suivante) sont très utiles.""",
            code_example="""# Compteur simple
compteur = 0
while compteur < 5:
    print(compteur)
    compteur += 1  # Important : modifier la variable pour éviter la boucle infinie

# Boucle avec break
i = 0
while True:
    print(i)
    i += 1
    if i >= 5:
        break  # Sort de la boucle

# Boucle avec continue
i = 0
while i < 5:
    i += 1
    if i == 3:
        continue  # Passe à l'itération suivante
    print(i)  # N'affichera pas 3""",
            order=2
        )

        quiz_boucles = Quiz.objects.create(
            lesson=lesson6,
            title="Quiz sur les boucles",
            description="Testez vos connaissances sur les boucles",
            passing_score=70
        )

        q6 = Question.objects.create(
            quiz=quiz_boucles,
            text="Quelle boucle est la plus adaptée pour parcourir une liste ?",
            order=1
        )
        Answer.objects.create(question=q6, text="for", is_correct=True)
        Answer.objects.create(question=q6, text="while", is_correct=False)
        Answer.objects.create(question=q6, text="if", is_correct=False)
        Answer.objects.create(question=q6, text="loop", is_correct=False)

        q7 = Question.objects.create(
            quiz=quiz_boucles,
            text="Que fait range(3) ?",
            order=2
        )
        Answer.objects.create(question=q7, text="Crée une liste [0, 1, 2]", is_correct=True)
        Answer.objects.create(question=q7, text="Crée une liste [1, 2, 3]", is_correct=False)
        Answer.objects.create(question=q7, text="Crée une liste [3]", is_correct=False)
        Answer.objects.create(question=q7, text="Erreur", is_correct=False)

        # 4. Cours sur les Fonctions
        course_fonctions = Course.objects.create(
            title="Fonctions en Python",
            slug="fonctions",
            description="Apprenez à créer et utiliser des fonctions en Python. Réutilisez votre code efficacement en organisant votre logique dans des fonctions.",
            order=4,
            is_active=True
        )

        lesson7 = Lesson.objects.create(
            course=course_fonctions,
            title="Définir une fonction",
            slug="definir-fonction",
            content="""Une fonction est un bloc de code réutilisable qui effectue une tâche spécifique.

Pour définir une fonction, on utilise le mot-clé def :
def nom_fonction():
    # code de la fonction
    return valeur  # optionnel

Une fonction peut :
- Prendre des paramètres (arguments)
- Retourner une valeur avec return
- Être appelée plusieurs fois

L'indentation définit le corps de la fonction.""",
            code_example="""# Fonction simple sans paramètres
def dire_bonjour():
    print("Bonjour !")

# Appeler la fonction
dire_bonjour()

# Fonction avec paramètres
def saluer(nom):
    print(f"Bonjour {nom} !")

saluer("Alice")
saluer("Bob")

# Fonction avec retour
def addition(a, b):
    resultat = a + b
    return resultat

somme = addition(5, 3)
print(somme)  # Affiche 8""",
            order=1
        )

        lesson8 = Lesson.objects.create(
            course=course_fonctions,
            title="Paramètres et valeurs par défaut",
            slug="parametres-defaut",
            content="""Les fonctions peuvent avoir des paramètres avec des valeurs par défaut.

Si un paramètre a une valeur par défaut, il devient optionnel lors de l'appel.

Vous pouvez aussi utiliser *args pour un nombre variable d'arguments positionnels et **kwargs pour des arguments nommés.""",
            code_example="""# Fonction avec valeur par défaut
def saluer(nom, message="Bonjour"):
    print(f"{message} {nom} !")

saluer("Alice")  # Utilise la valeur par défaut : "Bonjour Alice !"
saluer("Bob", "Salut")  # Remplace la valeur par défaut : "Salut Bob !"

# Fonction avec plusieurs valeurs par défaut
def creer_profil(nom, age=0, ville="Inconnue"):
    print(f"Nom: {nom}, Age: {age}, Ville: {ville}")

creer_profil("Alice")
creer_profil("Bob", 25)
creer_profil("Charlie", 30, "Paris")

# *args pour plusieurs arguments
def additionner(*nombres):
    total = 0
    for n in nombres:
        total += n
    return total

print(additionner(1, 2, 3))  # 6
print(additionner(10, 20, 30, 40))  # 100""",
            order=2
        )

        quiz_fonctions = Quiz.objects.create(
            lesson=lesson8,
            title="Quiz sur les fonctions",
            description="Testez vos connaissances sur les fonctions",
            passing_score=70
        )

        q8 = Question.objects.create(
            quiz=quiz_fonctions,
            text="Quel mot-clé utilise-t-on pour définir une fonction ?",
            order=1
        )
        Answer.objects.create(question=q8, text="function", is_correct=False)
        Answer.objects.create(question=q8, text="def", is_correct=True)
        Answer.objects.create(question=q8, text="fun", is_correct=False)
        Answer.objects.create(question=q8, text="define", is_correct=False)

        q9 = Question.objects.create(
            quiz=quiz_fonctions,
            text="Quel mot-clé utilise-t-on pour retourner une valeur ?",
            order=2
        )
        Answer.objects.create(question=q9, text="return", is_correct=True)
        Answer.objects.create(question=q9, text="retour", is_correct=False)
        Answer.objects.create(question=q9, text="result", is_correct=False)
        Answer.objects.create(question=q9, text="output", is_correct=False)

        q10 = Question.objects.create(
            quiz=quiz_fonctions,
            text="Qu'est-ce qu'un paramètre avec valeur par défaut ?",
            order=3
        )
        Answer.objects.create(question=q10, text="Un paramètre obligatoire", is_correct=False)
        Answer.objects.create(question=q10, text="Un paramètre optionnel avec une valeur prédéfinie", is_correct=True)
        Answer.objects.create(question=q10, text="Un paramètre qui ne peut pas être modifié", is_correct=False)
        Answer.objects.create(question=q10, text="Une erreur de syntaxe", is_correct=False)

        self.stdout.write(self.style.SUCCESS('Données de démonstration créées avec succès !'))
        self.stdout.write(f'{Course.objects.count()} cours créés')
        self.stdout.write(f'{Lesson.objects.count()} leçons créées')
        self.stdout.write(f'{Quiz.objects.count()} quiz créés')

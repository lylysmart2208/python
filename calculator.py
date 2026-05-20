# =========================================================
# IMPORTATION DE TKINTER
# =========================================================

# Tkinter permet de créer des interfaces graphiques en Python
from tkinter import *


# =========================================================
# CLASSE CALCULATOR
# =========================================================

# Une classe sert à regrouper :
# - des variables
# - des fonctions
# dans un seul objet

class Calculator:


    # =====================================================
    # CONSTRUCTEUR
    # =====================================================

    # __init__ s'exécute automatiquement
    # quand on crée l'objet Calculator()

    def __init__(self, master):


        # =================================================
        # CONFIGURATION DE LA FENÊTRE
        # =================================================

        # Titre de la fenêtre
        master.title("Calculator")

        # Taille de la fenêtre
        # 357x420 = largeur x hauteur
        # +0+0 = position sur l'écran
        master.geometry("357x420+0+0")

        # Couleur de fond
        master.configure(background="grey")

        # Empêche le redimensionnement
        master.resizable(False, False)


        # =================================================
        # VARIABLES PRINCIPALES
        # =================================================

        # StringVar() est une variable spéciale Tkinter
        # qui permet de mettre à jour automatiquement
        # le texte affiché dans le Entry

        self.equation = StringVar()

        # Cette variable contient l'expression mathématique
        # Exemple :
        # "5+2*3"

        self.entry_value = ""


        # =================================================
        # ZONE D'AFFICHAGE (ENTRY)
        # =================================================

        # Entry = zone de texte

        self.display = Entry(

            # Fenêtre parent
            master,

            # Largeur
            width=17,

            # Couleur de fond
            bg="#ccddff",

            # Police
            font=("Arial Bold", 28),

            # Variable liée au texte affiché
            textvariable=self.equation,

            # Texte aligné à droite
            justify="right",

            # readonly :
            # l'utilisateur ne peut pas écrire au clavier
            state="readonly"
        )


        # Positionnement du Entry
        self.display.place(x=0, y=0)



        # =================================================
        # LISTE DES BOUTONS
        # =================================================

        # Chaque tuple contient :
        # (texte, position x, position y)

        buttons = [

            ('(', 0, 50),
            (')', 90, 50),
            ('%', 180, 50),
            ('/', 270, 50),

            ('1', 0, 125),
            ('2', 90, 125),
            ('3', 180, 125),
            ('*', 270, 125),

            ('4', 0, 200),
            ('5', 90, 200),
            ('6', 180, 200),
            ('-', 270, 200),

            ('7', 0, 275),
            ('8', 90, 275),
            ('9', 180, 275),
            ('+', 270, 275),

            ('C', 0, 350),
            ('0', 90, 350),
            ('.', 180, 350),
            ('=', 270, 350)
        ]


        # =================================================
        # CRÉATION AUTOMATIQUE DES BOUTONS
        # =================================================

        # La boucle parcourt tous les boutons

        for (text, x, y) in buttons:


            # =============================================
            # BOUTON =
            # =============================================

            if text == '=':

                Button(

                    # Fenêtre parent
                    master,

                    # Taille du bouton
                    width=11,
                    height=4,

                    # Texte affiché
                    text=text,

                    # Style
                    relief='flat',

                    # Couleur
                    bg='lightblue',

                    # Fonction exécutée au clic
                    command=self.solve

                ).place(x=x, y=y)



            # =============================================
            # BOUTON CLEAR
            # =============================================

            elif text == 'C':

                Button(

                    master,

                    width=11,
                    height=4,

                    text=text,

                    relief='flat',

                    bg='white',

                    # Fonction clear()
                    command=self.clear

                ).place(x=x, y=y)



            # =============================================
            # AUTRES BOUTONS
            # =============================================

            else:

                Button(

                    master,

                    width=11,
                    height=4,

                    text=text,

                    relief='flat',

                    bg='white',

                    # lambda permet d'envoyer
                    # la valeur du bouton à show()

                    command=lambda t=text: self.show(t)

                ).place(x=x, y=y)



    # =====================================================
    # MISE À JOUR DE L'ÉCRAN
    # =====================================================

    def update_display(self):


        # Le Entry est readonly
        # donc on le remet temporairement en normal

        self.display.config(state='normal')


        # Met à jour le texte affiché
        self.equation.set(self.entry_value)


        # Rebloque le Entry
        self.display.config(state='readonly')



    # =====================================================
    # AFFICHAGE DES VALEURS
    # =====================================================

    def show(self, value):


        # Liste des erreurs possibles
        errors = [

            "Impossible division by 0",
            "Syntax Error",
            "Error",
            "Empty"
        ]


        # Si une erreur est affichée
        # on efface automatiquement

        if self.entry_value in errors:
            self.entry_value = ""


        # Ajoute la valeur cliquée
        # Exemple :
        #
        # "" + "5" = "5"
        # "5" + "+" = "5+"

        # Liste des opérateurs
        operators = ['+', '-', '*', '/', '%']

        # Vérifie le dernier caractère
        if len(self.entry_value) > 0:

            last_char = self.entry_value[-1]

            # Empêche :
            # ++
            # --
            # **
            # //
            # %%
            # +*
            # /+
            # etc.

            if last_char in operators and str(value) in operators:
                return

        # Empêche de commencer par certains opérateurs
        if self.entry_value == "" and str(value) in ['*', '/', '%']:
            return

        self.entry_value += str(value)


        # Met à jour l'écran
        self.update_display()



    # =====================================================
    # EFFACER L'ÉCRAN
    # =====================================================

    def clear(self):


        # Vide l'expression
        self.entry_value = ""


        # Actualise l'affichage
        self.update_display()



    # =====================================================
    # EFFECTUER LE CALCUL
    # =====================================================

    def solve(self):


        # try permet de tester un code
        # sans faire planter le programme

        try:


            # Si l'utilisateur clique sur =
            # sans rien écrire

            if self.entry_value == "":

                self.entry_value = "Empty"


            else:

                # eval() calcule l'expression
                #
                # Exemple :
                # eval("5+2*3")
                #
                # Résultat :
                # 11

                result = eval(self.entry_value)


                # Convertit le résultat en texte
                self.entry_value = str(result)



        # =============================================
        # ERREUR : division par zéro
        # =============================================

        except ZeroDivisionError:

            self.entry_value = "Impossible division by 0"



        # =============================================
        # ERREUR : syntaxe incorrecte
        # =============================================

        except SyntaxError:

            self.entry_value = "Syntax Error"



        # =============================================
        # AUTRES ERREURS
        # =============================================

        except:

            self.entry_value = "Error"


        # Met à jour l'écran
        self.update_display()



# =========================================================
# PROGRAMME PRINCIPAL
# =========================================================

# Création de la fenêtre principale

root = Tk()


# Création de l'objet Calculator

calculator = Calculator(root)


# Boucle infinie de la fenêtre
# garde la fenêtre ouverte

root.mainloop()

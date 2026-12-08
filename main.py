from catalogue import ajouter_livre, supprimer_livre, rechercher_par_auteur
from emprunts import emprunter_livre, rendre_livre
from statistiques import livres_disponibles, liste_disponibles

def main():
    catalogue  = {"978-0131103627" : {"titre": "The C Programming Language", "auteur" : "Kernighan & Ritchie", "disponible": True},
        "978-0262033848" : {"titre": "Introduction to Algorithms", "auteur" : "Cormen et al.", "disponible": True},
        "978-0596007973" : {"titre": "Learning Python", "auteur" : "Mark Lutz", "disponible": True},
        "978-0132350884" : {"titre": "Clean Code", "auteur" : "Robert C.Martin", "disponible": True},
        "978-1491957660" : {"titre": "Fluent Python", "auteur" : "Luciano Ramalho", "disponible": True},
        "978-0201616224" : {"titre": "The Pragmatic Programmer", "auteur" : "Andrew Hunt & David Thomas", "disponible": True},
        "978-1449355739" : {"titre": "Python for Data Analysis", "auteur" : "WesMcKinney", "disponible": True},
        "978-1492071266" : {"titre": "Python Cookbook", "auteur" : "David Beazley & Brian K. Jones", "disponible": True}}
    emprunts = {}
    #1. quelques ajouts d'exemple
    ajouter_livre(catalogue, "978-0131103627", "The C Programming Language", "Kernighan & Ritchie")
    ajouter_livre(catalogue, "978-0262033848", "Introduction to Algorithms", "Cormen et al.")
    emprunter_livre(catalogue, "978-0131103627", "Alice", emprunts)
    print("Livres disponibles:", livres_disponibles(catalogue))
    print("Liste disponibles:", liste_disponibles(emprunts))

    livres_CR = rechercher_par_auteur(catalogue, "Cormen et al.")
    print("Livres de Cormen:", livres_CR)
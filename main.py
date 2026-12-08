from catalogue import ajouter_livre, supprimer_livre, rechercher_par_auteur
from emprunts import emprunter_livre, rendre_livre
from statistiques import livres_disponibles, liste_disponibles

def main():
    catalogue = {}
    emprunts = {}
    #1. quelques ajouts d'exemple
    ajouter_livre(catalogue, "978-0131103627", "The C Programming Language", "Kernighan & Ritchie")
    ajouter_livre(catalogue, "978-0262033848", "Introduction to Algorithms", "Cormen et al.")
    emprunter_livre(catalogue, "978-0131103627", "Alice", emprunts)
    print("Livres disponibles:", livres_disponibles(catalogue))
    print("Liste disponibles:", liste_disponibles(emprunts))

    livres_CR = rechercher_par_auteur(catalogue, "Cormen et al.")
    print("Livres de Cormen:", livres_CR)
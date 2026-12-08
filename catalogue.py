catalogue  = {"978-0131103627" : {"titre": "The C Programming Language", "auteur" : "Kernighan & Ritchie", "disponible": True},
        "978-0262033848" : {"titre": "Introduction to Algorithms", "auteur" : "Cormen et al.", "disponible": True},
        "978-0596007973" : {"titre": "Learning Python", "auteur" : "Mark Lutz", "disponible": True},
        "978-0132350884" : {"titre": "Clean Code", "auteur" : "Robert C.Martin", "disponible": True},
        "978-1491957660" : {"titre": "Fluent Python", "auteur" : "Luciano Ramalho", "disponible": True},
        "978-0201616224" : {"titre": "The Pragmatic Programmer", "auteur" : "Andrew Hunt & David Thomas", "disponible": True},
        "978-1449355739" : {"titre": "Python for Data Analysis", "auteur" : "WesMcKinney", "disponible": True},
        "978-1492071266" : {"titre": "Python Cookbook", "auteur" : "David Beazley & Brian K. Jones", "disponible": True}}

def ajouter_livre(catalogue: dict, isbn: str, titre: str, auteur: str) -> None:
     if isbn in catalogue:
          print("Erreur", isbn, "Existe déja")
          return
     catalogue[isbn] = {"titre": titre, "auteur": auteur, "disponibilité": True}
ajouter_livre(catalogue, "999-2929484848", " Le petit Prince", "Saint-Exupéry")

def supprimer_livre(catlogue: dict, isbn: str) -> bool:
    succes = catalogue.pop(isbn, None)
    if succes is not None:
        return True
    return False

def livres_disponibles(catalogue):
    compteur = 0
    for livre in catalogue.values():
        if livre["disponible"]:
            compteur += 1
    return compteur

def rechercher_par_auteur(catalogue: dict, auteur: str) -> list:
    resultats = {}
    for isbn, infos in catalogue.items():
        if auteur.lower() in infos["auteur"].lower():
            resultats[isbn] = infos
    return resultats

def liste_disponibles(catalogue:dict) -> list:
    resultat= []
    for isbn, infos in catalogue.items():
        if infos["disponibilité"] == True:
            resultat.append({"isbn": isbn, "titre": infos["titre"], "auteur": infos["auteur"],})
    return resultat
disponibles = liste_disponibles(catalogue)

for livre in disponibles:
    print(str(livre) + "\n")

def nombre_disponibles(catalogue: dict) -> int:
    compteur = 0
    for isbn, infos in catalogue.items():
        if infos["disponibilité"] == True:
            compteur += 1
    return compteur

nombre_dispo= nombre_disponibles(catalogue)

print(nombre_dispo)

from main import *
from main import emprunter_livre
def emprunter_livre(catalogue: dict, isbn: str, utilisateur: str, emprunts: dict) -> bool:
    """
    """

def rendre_livre(catalogue: dict, isbn: str, utilisateur: str, emprunts: dict) -> bool:
    """
    Si l'utilisateur a bien l'isbn dans ses emprunts, remet disponible(True),
    retire isbn de l'utilisateur. Renvoie True si succès, False sinon.
    """

    #Vérifier que l'utilisateur existe dans les emprunts
    if emprunts.get("utilisateur") == True:
        #Vérifier que l'utilsateur à bien emprunté ce livre
        if utilisateur.get() == emprunts.get():
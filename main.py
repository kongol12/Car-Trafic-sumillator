# On importe la classe Simulation qui contient toute la logique du programme.
from traffic.Simulation import Simulation


# Cette condition verifie que ce fichier est lance directement.
# Si le fichier est importe ailleurs, le code ci-dessous ne s'execute pas.
if __name__ == "__main__":
    # Point d'entree du programme : on cree la simulation puis on lance Tkinter.
    # On cree un objet Simulation pour preparer la fenetre, les routes, les feux et les voitures.
    simulation = Simulation()

    # On lance la boucle principale de la simulation.
    # Tkinter garde la fenetre ouverte et met l'affichage a jour.
    simulation.run()

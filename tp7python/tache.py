
from datetime import datetime
import copy


class ValidationMixin:
    def valider(self):
        if not isinstance(self.titre, str) or not self.titre.strip():
            raise ValueError("Le titre est obligatoire.")


class HistoriqueMixin:
    def __init__(self):
        self.historique = []

    def enregistrer_historique(self):
        ancien_etat = {
            "description": self.description,
            "date": datetime.now()
        }
        self.historique.append(copy.deepcopy(ancien_etat))


class JournalisationMixin:
    def journaliser(self, action):
        print(f"[Journal] {datetime.now()} : {action}")


class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):

    def __init__(self, titre, description):
        self.titre = titre
        self.description = description
        self.date_creation = datetime.now()

        HistoriqueMixin.__init__(self)

        self.valider()
        self.journaliser(f"Création de la tâche '{self.titre}'")

    def mettre_a_jour(self, description):
        self.enregistrer_historique()
        self.description = description
        self.valider()
        self.journaliser(f"Modification de la tâche '{self.titre}'")

    def afficher_historique(self):
        print("Historique des modifications :")

        for etat in self.historique:
            print(etat)


# Programme principal
tache = Tache("Projet Python", "Créer les classes")

tache.mettre_a_jour("Ajouter les mixins")
tache.mettre_a_jour("Terminer le projet")

print("\nDescription actuelle :", tache.description)

tache.afficher_historique()

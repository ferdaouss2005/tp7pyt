
import json
from datetime import datetime


class Serializable:
    def to_json(self):
        donnees = {
            "id": self.id,
            "description": self.description
        }
        return json.dumps(donnees, ensure_ascii=False)

    @classmethod
    def from_json(cls, json_str):
        donnees = json.loads(json_str)
        return cls(**donnees)


class Historisable:
    def __init__(self):
        self.historique = []

    def enregistrer_etat(self):
        self.historique.append({
            "date": datetime.now(),
            "description": self.description
        })


class Journalisable:
    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")


class Horodatable:
    def horodater(self):
        return datetime.now()


class Contrat(Serializable, Historisable, Journalisable, Horodatable):

    def __init__(self, id, description):
        Historisable.__init__(self)
        self.id = id
        self.description = description

    def modifier(self, nouvelle_desc):
        self.journaliser(f"Modification du contrat {self.id}")
        self.enregistrer_etat()
        self.description = nouvelle_desc
        print("Date de modification :", self.horodater())


# Programme principal
c = Contrat(1, "Initial")

c.modifier("Révisé")

print(c.to_json())

print("Historique :")
for etat in c.historique:
    print(etat)

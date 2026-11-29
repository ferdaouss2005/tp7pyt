
from datetime import datetime
import json


class Horodatable:
    def horodatage(self):
        return datetime.now()


class Validable:
    def valider(self):
        if not self.titre or not self.titre.strip():
            raise ValueError("Titre manquant")

        print("Validation OK")


class Serializable:
    def to_json(self):
        return json.dumps(self.__dict__, ensure_ascii=False, default=str)


class Historisable:
    def __init__(self):
        self.historique = []

    def enregistrer_action(self, action):
        self.historique.append({
            "action": action,
            "date": datetime.now()
        })


class Document(Horodatable, Validable, Serializable, Historisable):

    def __init__(self, titre, contenu):
        self.titre = titre
        self.contenu = contenu
        Historisable.__init__(self)

    def sauvegarder(self):
        date = self.horodatage()
        self.valider()
        self.enregistrer_action("Sauvegarde")

        print(f"[LOG] Action à {date}")
        print(f"Document '{self.titre}' sauvegardé.")


# Programme principal
doc = Document("Rapport", "Contenu important")
doc.sauvegarder()

print("Historique :", doc.historique)
print("JSON :", doc.to_json())

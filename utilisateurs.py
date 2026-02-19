from abc import ABC, abstractmethod
from datetime import datetime


class Utilisateur(ABC):
    def __init__(self, nom, email):
        self._nom = nom
        self._email = email

    @property
    def nom(self):
        return self._nom

    @abstractmethod
    def afficher_profil(self):
        pass


class Employe(Utilisateur):
    def __init__(self, nom, email):
        super().__init__(nom, email)
        self._equipements_affectes = []

    def afficher_profil(self):
        return f"Employé: {self.nom} | Email: {self._email}"

    def demander_equipement(self, equipement):
        if equipement.etat == "Disponible":
            equipement.marquer_affecte()
            self._equipements_affectes.append({
                "equipement": equipement,
                "date_affectation": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
            print("✅ Équipement affecté avec succès.")
        else:
            print("❌ Équipement non disponible.")

    def restituer_equipement(self, equipement):
        for item in self._equipements_affectes:
            if item["equipement"] == equipement:
                equipement.marquer_disponible()
                self._equipements_affectes.remove(item)
                print("✅ Équipement restitué.")
                return
        print("❌ Cet équipement n'est pas affecté à cet employé.")


class Administrateur(Utilisateur):
    def afficher_profil(self):
        return f"Administrateur: {self.nom} | Email: {self._email}"

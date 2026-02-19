from datetime import datetime, timedelta


class Affectation:
    def __init__(self, equipement, utilisateur, duree_jours):
        self.equipement = equipement
        self.utilisateur = utilisateur
        self.date_affectation = datetime.now()
        self.date_retour_prevue = self.date_affectation + timedelta(days=duree_jours)

    def est_en_retard(self):
        return datetime.now() > self.date_retour_prevue

    def afficher_details(self):
        return f"""
        Equipement: {self.equipement.nom}
        Utilisateur: {self.utilisateur.nom}
        Date affectation: {self.date_affectation}
        Retour prévu: {self.date_retour_prevue}
        """

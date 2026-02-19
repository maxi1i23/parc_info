import json
import equipements

Ordinateur = equipements.Ordinateur
Imprimante = equipements.Imprimante



class ParcInformatique:
    def __init__(self):
        self.liste_equipements = []
        self.utilisateurs = []

    def ajouter_equipement(self, equipement):
        self.liste_equipements.append(equipement)

    def supprimer_equipement(self, id):
        self.liste_equipements = [
            eq for eq in self.liste_equipements if eq.id != id
        ]

    def rechercher_equipement(self, id):
        for eq in self.liste_equipements:
            if eq.id == id:
                return eq
        return None

    def ajouter_utilisateur(self, user):
        self.utilisateurs.append(user)

    def sauvegarder_donnees(self):
        data = [eq.to_dict() for eq in self.liste_equipements]
        with open("data.json", "w") as f:
            json.dump(data, f, indent=4)
        print("💾 Données sauvegardées.")

    def charger_donnees(self):
        try:
            with open("data.json", "r") as f:
                data = json.load(f)

                for item in data:
                    if item["type"] == "Ordinateur":
                        eq = Ordinateur(
                            item["id"],
                            item["nom"],
                            item["processeur"],
                            item["ram"],
                            item["disque"]
                        )
                    elif item["type"] == "Imprimante":
                        eq = Imprimante(
                            item["id"],
                            item["nom"],
                            item["type_imp"],
                            item["couleur"]
                        )
                    else:
                        continue

                    if item["etat"] == "Affecté":
                        eq.marquer_affecte()
                    elif item["etat"] == "En maintenance":
                        eq.marquer_maintenance()

                    self.liste_equipements.append(eq)

            print("📂 Données chargées.")
        except FileNotFoundError:
            print("⚠️ Aucune sauvegarde trouvée.")

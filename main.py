from parc import ParcInformatique
from equipements import Ordinateur, Imprimante
from utilisateurs import Employe, Administrateur

parc = ParcInformatique()
parc.charger_donnees()

admin = Administrateur("Admin", "admin@company.com")
parc.ajouter_utilisateur(admin)

while True:
    print("\n===== MENU PARC INFORMATIQUE =====")
    print("1. Ajouter Ordinateur")
    print("2. Ajouter Imprimante")
    print("3. Afficher équipements")
    print("4. Sauvegarder")
    print("5. Quitter")

    choix = input("Choix : ")

    if choix == "1":
        id = int(input("ID: "))
        nom = input("Nom: ")
        cpu = input("Processeur: ")
        ram = int(input("RAM: "))
        disque = int(input("Disque: "))
        parc.ajouter_equipement(Ordinateur(id, nom, cpu, ram, disque))

    elif choix == "2":
        id = int(input("ID: "))
        nom = input("Nom: ")
        type_imp = input("Type (laser/jet): ")
        couleur = input("Couleur (oui/non): ")
        parc.ajouter_equipement(Imprimante(id, nom, type_imp, couleur))

    elif choix == "3":
        for eq in parc.liste_equipements:
            print(eq.afficher_details())

    elif choix == "4":
        parc.sauvegarder_donnees()

    elif choix == "5":
        print("Au revoir 👋")
        break

    else:
        print("Choix invalide.")

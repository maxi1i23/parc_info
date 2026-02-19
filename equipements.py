from abc import ABC, abstractmethod


class Equipement(ABC):
    def __init__(self, id, nom):
        self._id = id
        self._nom = nom
        self._etat = "Disponible"

    @property
    def id(self):
        return self._id

    @property
    def nom(self):
        return self._nom

    @property
    def etat(self):
        return self._etat

    def marquer_disponible(self):
        self._etat = "Disponible"

    def marquer_affecte(self):
        self._etat = "Affecté"

    @abstractmethod
    def afficher_details(self):
        pass


class Ordinateur(Equipement):
    def __init__(self, id, nom, processeur, ram, disque):
        super().__init__(id, nom)
        self.processeur = processeur
        self.ram = ram
        self.disque = disque

    def afficher_details(self):
        return f"{self.nom} - {self.processeur}"


class Imprimante(Equipement):
    def __init__(self, id, nom, type_imp, couleur):
        super().__init__(id, nom)
        self.type_imp = type_imp
        self.couleur = couleur

    def afficher_details(self):
        return f"{self.nom} - {self.type_imp}"

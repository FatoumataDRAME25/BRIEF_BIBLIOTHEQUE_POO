from abc import ABC , abstractmethod

class Document:
    def __init__(self, titre, auteur, type):
        self._titre = titre
        self._auteur= auteur
        self._type= type
        self.__disponibilite = True

    @property
    def titre(self):
        return self._titre
    
    @property
    def auteur(self):
        return self.auteur
    
    @property
    def type(self):
        return self.type

    @property
    def disponibilite(self):
        return self.__disponibilite
    
    def emprunter(self):
        if not self.__disponibilite:
            raise PermissionError("Le livre est emprunte")
        return self.__disponibilite
    
    def retourner(self):
        if self.__disponibilite:
            raise PermissionError("Le livre n'a pas ete emprunte")
        
    @abstractmethod

    def __str__(self):
        pass

class Livre(Document):

    def __str__(self):
        status = 'Disponible' if self.__disponibilite else 'En pret'
        return f"Titre : {self._titre} \n   Auteur : {self._auteur} \n   Type : {self._type} \n   Status : {status}"
    
class Magazine(Document):
    def __str__(self):

        status = 'Disponible' if self.__disponibilite  else 'En pret'
        return f"Titre : {self._titre} \n   Auteur : {self._auteur} \n   Type : {self._type} \n   Status : {status}"
    
class Membre:
    def __init__(self, nom_complet):
        self.nom_complet = nom_complet
        self.__document_empruntes = []

    @property
    def document_empruntes(self):
        return self.document_empruntes
    
    def ajouter_document(self, doc):
        self.__document_empruntes.append(doc)

    def supprimer_document(self, doc):
        self.__document_empruntes.remove(doc)

    def __str__(self):
        if not self.__document_empruntes:
            return f"{self.nom_complet} - Aucun emprunt"
        else:
            titres = [doc.titre for doc in self.__document_empruntes]
            return f"{self.nom_complet} - Emprunts: \n{"\n".join(titres)}"
        
class Bibliothecaire:
    def __init__(self):
        self.livres = []
        self.membres = []
    
    # def ajouter_livre():
        
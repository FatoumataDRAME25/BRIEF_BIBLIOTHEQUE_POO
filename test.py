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
        return self._auteur
    
    @property
    def type(self):
        return self._type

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

    def __init__(self, titre, auteur, type, isbn):
        super().__init__(titre, auteur, type)
        self.__disponibilite = True
        self._isbn = isbn

    @property
    def isbn(self):
        return self._isbn
    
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
        self.documents = []
        self.membres = []
    
    def recherche_document(self, titre):
        
        for doc in self.documents:
            if doc.titre.strip().lower() == titre.strip().lower():
                return doc
            return None
                
    def recherche_membre(self, nom_complet):
        
        for membre in self.membres:
            if membre.nom_complet.strip().lower() == nom_complet.strip().lower():
                return membre
            return None
                

    def ajouter_livre(self, titre, auteur, type, isbn):
        if self.recherche_document(titre) is not None:
            raise PermissionError("Ce livre existe déjà")
        
        livre = Livre(titre, auteur, type, isbn)
        self.documents.append(livre)
        print("Livre ajouté dans la bibliotèque")

    def ajouter_magazine(self, titre, auteur, type):
        if self.recherche_document(titre) is not None:
            raise ValueError("Ce magazine existe déjà")
        
        magazine = Magazine(titre, auteur, type)
        self.documents.append(magazine)
        print(f"Magazine ajouté dans la bibliothèque")

    def ajouter_membre(self, nom_complet):
        if self.recherche_membre(nom_complet) is not None:
            raise PermissionError("Ce membre existe déjà")
        
        membre = Membre(nom_complet)
        self.membres.append(membre)
        print(f"{membre} ajouté comme membre de la bibliothèque")
        

    def valider_pret(self, nom_complet, titre):
        membre = self.recherche_membre(nom_complet)
        if membre is None:
            raise ValueError("Membre introuvable")
        
        doc = self.recherche_document(titre)
        if doc is None:
            raise ValueError("Document introuvable")
        
        membre.emprunter()
        doc.ajouter_document()
        print(f"Le livre {titre} est emprunté par {nom_complet}")

    def retour(self, nom_complet, titre):
        membre = self.recherche_membre(nom_complet)
        if membre is None:
            raise PermissionError("Membre introuvable")
        
        doc = self.recherche_document(titre)
        if doc is None:
            raise PermissionError("Document introuvable")
        
        if doc not in membre.document_empruntes:
            raise PermissionError(f"{membre} n'a pas emprunté le document {titre}")
        
        doc.retourner()
        membre.supprimer_document()
        print(f"Le membre {membre} a rendu le document {titre}")

    def afficher_document(self):
    
        if not self.documents:
            print("Aucuun document trouvé ")
        for i,doc in enumerate(self.documents, 1):
            print (f"{i}. {doc}")
        
    def afficher_membre(self):
        if not self.membres:
            print("Aucun membre trouvé")
        for i, membre in enumerate(self.membres,1):
            print(f"{i}. {membre}")


class Menu:
    def __init__(self):
        self.manager = Bibliothecaire()

    def saisie(texte):
        texte = input("Texte: ").strip()
        if not texte or texte != texte.isalnum():
            print("Ce champ doit etre un alphanumérique non nul")
        return texte

    
    def lancer(self):
        while True:
            print("""\n MENU PRINCIPAL\n
                1.Ajouter un livre
                2. Ajouter un magazine
                3. Inscrire un membre
                4. Valider un pret
                5. Enregistrer un retour
                6. Afficher tous les livres
                7. Aficher tous les membres
                0. Quitter\n """)
            choix = int(input("Entrer un option: "))
            match choix:
                case 1:
                    titre = input("Titre: ")
                    auteur = input("Auteur: ")
                    type = input("Type: ")
                    isbn = input("ISBN: ")
                    self.manager.ajouter_livre(titre, auteur, type, isbn)
                
                case 2:
                    titre = input("Titre: ")
                    auteur = input("Auteur: ")
                    type = input("Type: ")
                    self.manager.ajouter_magazine(titre, auteur, type)
                case 6:
                    self.manager.afficher_document()
                
                case 7:
                    self.manager.afficher_membre()
                case 0:
                    print("Au revoir")
                    exit()
menu = Menu()
menu.lancer()
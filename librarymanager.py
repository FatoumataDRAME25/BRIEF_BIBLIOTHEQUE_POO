from book import Book
from magazine import Magazine
from member import Member



class LibraryManager:
    def __init__(self):
        self.__members_list = []
        self.__book_list = []
    
    def find_document(self, title):
        for doc in self.__book_list:
            if doc.title.lower() == title.strip().lower():
                return doc
        return None
    
    def find_member(self, full_name):
        for member in self.__members_list:
            if member.full_name.lower() == full_name.strip().lower():
                return member
        return None

    def add_book(self, title, author, type, isbn):
        if self.find_document(title) is not None:
            raise ValueError(f'{title} existe déjà dans la bibliothèque.')
        
        book = Book(title, author, type, isbn)
        self.__book_list.append(book)
        print(f'{title} ajouté dans la biblothèque.')
    

    def add_magazine(self, title, author, type):
        if self.find_document(title) is not None:
            raise ValueError(f'{title} existe déjà dans la bibliothèque.')
        
        magazine = Magazine(title, author, type)
        self.__book_list.append(magazine)
        print(f'{title} ajouté dans la biblothèque.')

    def register_members(self, full_name):
        if self.find_member(full_name) is not None:
            raise ValueError(f'{full_name} est déjà inscrit.')
        
        member = Member(full_name)
        self.__members_list.append(member)
        print(f'{full_name} inscrit dans le registre de la biblothèque.')
    
    def validate_loan(self, member_name, title):
        member = self.find_member(member_name)
        if member is None:
            raise ValueError(f'Membre introuvable !')
        
        doc = self.find_document(title)
        if doc is None:
            raise ValueError(f'Livre introuvable !')
        
        # if not book.available:
        #     raise PermissionError(f'Le livre est déjà emprunté.')
        
        doc.borrow()
        member.add_borrow(doc)
        print(f'Prêt validé : {doc.title} prêté à {member.full_name}')
    
    def return_book(self, member_name, title):
        member = self.find_member(member_name)
        if member is None:
            raise ValueError(f'Membre introuvable !')
        
        doc = self.find_document(title)
        if doc is None:
            raise ValueError(f'Livre introuvable !')
        
        if doc not in member.borrowed:
            raise PermissionError(f"{member_name} n'a pas emprunté {title}.")
        
        doc.return_document()
        member.remove_document(doc)
        print(f'Retour enregistré : {doc.title} rendu par {member.full_name}.')
    
    def display_books(self):
        print('\n------- CATALOGUE -------')
        if not self.__book_list:
            print('Aucun livre enregistré')
        
        for i, book in enumerate(self.__book_list, 1):
            print(f'{i}. {book}')
    
    def display_members(self):
        print('\n------- MEMBRES-------')


        if not self.__members_list:
            print('Aucun membre enregistré')
        
        for i, member in enumerate(self.__members_list, 1):
            print(f'{i}. {member}')


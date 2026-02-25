import mysql.connector

from book import Book
from magazine import Magazine
from member import Member


def connect_to_db():
    return mysql.connector.connect(
        host="localhost",
        user="simplon",
        password="passer123",
        database="library_manager"
    )
connection = connect_to_db()
cursor = connection.cursor(dictionary=True)


class LibraryManager:
    
    def find_document(self, title):
        try:
            cursor.execute(""" SELECT * FROM Documents WHERE title = %s """, (title,))
            return cursor.fetchone()
        except Exception as e:
            print(f'{e}')
    
    def find_member(self, full_name):
        try:
            cursor.execute(""" SELECT * FROM Members WHERE fullname = %s """, (full_name,))
            return cursor.fetchone()
        except Exception as e:
            return e

    def add_book(self, title, author, type, isbn):
        if self.find_document(title) is not None:
            raise ValueError(f'{title} existe déjà dans la bibliothèque.')
        
        cursor.execute(""" INSERT INTO Documents (title, author, type, isbn) VALUES(%s, %s, %s, %s) """, (title, author, type, isbn))
        connection.commit()
        print(f'{title} ajouté dans la biblothèque.')
    

    def add_magazine(self, title, author, type):
        if self.find_document(title) is not None:
            raise ValueError(f'{title} existe déjà dans la bibliothèque.')
        
        cursor.execute(""" INSERT INTO Documents (title, author, type) VALUES (%s, %s, %s) """, (title, author, type))
        connection.commit()
        print(f'{title} ajouté dans la biblothèque.')

    def register_members(self, full_name, phone):
        if self.find_member(full_name) is not None:
            raise ValueError(f'{full_name} est déjà inscrit.')
        
        cursor.execute(""" INSERT INTO Members (fullname, phone) VALUES (%s, %s) """, (full_name, phone))
        connection.commit()
        print(f'{full_name} inscrit dans le registre de la biblothèque.')
    
    def validate_loan(self, member_name, title):
        member = self.find_member(member_name)
        if member is None:
            raise ValueError(f'Membre introuvable !')
        
        doc = self.find_document(title)
        if doc is None:
            raise ValueError(f'Livre introuvable !')
        
        if doc['is_available'] != 1:
            raise PermissionError(f'Le livre est déjà emprunté.')
        
        cursor.execute(""" INSERT INTO Emprunts (member_id, document_id) VALUES (%s, %s) """, (member['id'], doc['id']))
        connection.commit()
        borrow = cursor.fetchone()
        print(borrow)
        cursor.execute(""" UPDATE Documents SET is_available = 0 WHERE id = %s """, (borrow['document_id'],))
        connection.commit()
        print(f'Prêt validé : {doc['title']} prêté à {member['fullname']}')
    
    def return_book(self, member_name, title):
        member = self.find_member(member_name)
        if member is None:
            raise ValueError(f'Membre introuvable !')
        
        doc = self.find_document(title)
        if doc is None:
            raise ValueError(f'Livre introuvable !')
        
        # if doc not in member.borrowed:
        #     raise PermissionError(f"{member_name} n'a pas emprunté {title}.")
          
        # doc.return_document()
        # member.remove_document(doc)
        cursor.execute(""" SELECT * FROM Emprunts WHERE member_id = %s AND document_id = %s """, (member['id'], doc['id']))
        loan = cursor.fetchone()

        cursor.execute(""" DELETE FROM Emprunts WHERE member_id = %s AND document_id = %s """, (loan['member_id'], loan['document_id']))

        cursor.execute(""" UPDATE Documents SET is_available = 1 WHERE document_id = %s """, (loan['document_id'],))

        print(f'Retour enregistré : {doc.title} rendu par {member.full_name}.')
    
    def display_books(self):
        print('\n------- CATALOGUE -------')
        cursor.execute(""" SELECT * FROM Documents """)
        resultats = cursor.fetchall()
        if resultats:
            for id, title, author, type, isbn, is_available in resultats:
                print(f'ID:{id} | Titre: {title} | Auteur: {author} | Type: {type} | ISBN: {isbn} | Disponibilité: {is_available}')
        
        else:
            print("Aucun livre n'a ete enregistre")
    
    # def display_members(self):
    #     print('\n------- MEMBRES-------')


    #     if not self.__members_list:
    #         print('Aucun membre enregistré')
        
    #     for i, member in enumerate(self.__members_list, 1):
    #         print(f'{i}. {member}')

# cursor.close()
# connection.close()
from librarymanager import LibraryManager, connect_to_db
from users import User


connection = connect_to_db()
cursor = connection.cursor()
library = LibraryManager()

# library.add_book('Une si longue lettre', 'Mariama BA', 'Livre', '6798F')
# library.add_book('Vol de nuit', 'Antoine de Saint-Exupéry', 'Livre', '1234B')
# library.add_book("Sous l'orage", 'Seydou Bodjan', 'Livre', '456D')
# library.add_magazine('Teranga Economie', 'Cheikh Fall', 'Magazine')

# library.register_members('Abdoulaye DIALLO', '778183858')
# library.register_members('Cheikh Saliou TALLA', '771234567')
user = User()

def user_input(text):
    user_input = input(text).strip()
    if not user_input:
        raise ValueError('Ce champ ne peut pas être vide.')
    return user_input

def display_menu():
    print(
        """\n------ GESTIONNAIRE DE BIBLIOTHÈQUE ------\n
        1. Ajouter un livre
        2. Ajouter un magazine
        3. Inscrire un membre
        4. Valider un prêt
        5. Enregistrer un retour
        6. Afficher tous les livres
        7. Afficher tous les membres
        0. Quitter
        """
    )

    while True:
        choice = input('Choisissez une option valide : ').strip()

        if not choice.isdigit():
            print('Veuillez choisir une option valide.')
            continue

        try:
            match choice:
                case '1':
                    print('\n------- AJOUTER UN LIVRE -------')
                    title = user_input('Titre : ')
                    author = user_input('Auteur : ')
                    type = user_input('Type : ')
                    isbn = user_input('ISBN : ')
                    library.add_book(title, author,type, isbn)
                
                case '2':
                    print('\n---------AJOUTER UN MAGAZINE---------')
                    title = user_input('Titre : ')
                    author = user_input('Auteur : ')
                    type = user_input('Type : ')
                    library.add_magazine(title, author, type)
                case '3':
                    print('\n------- INSCRIRE UN MEMBRE -------')
                    full_name = user_input('Nom complet : ')
                    phone = user_input('Téléphone : ')
                    library.register_members(full_name, phone)
                
                case '4':
                    print('\n------- VALIDER UN PRÊT -------')
                    member_name = user_input('Nom complet : ')
                    book_title = user_input('Titre du livre : ')
                    library.validate_loan(member_name, book_title)
                
                case '5':
                    print('\n------- ENREGISTRER UN RETOUR -------')
                    member_name = user_input('Nom complet : ')
                    book_title = user_input('Titre du livre : ')
                    library.return_book(member_name, book_title)
                
                case '6':
                    library.display_books()
                
                # case '7':
                #     library.display_members()
                
                case '0':
                    print('\nJajeuf !')
                    break

                case _:
                    print('Entrez une option valide')
        except (ValueError, PermissionError) as e:
            print(f'\nERREUR : {e}')
    
def verify_login():
    while True:
        if user.login():
            display_menu()
            break
        else:
            print("Erreur lors de la connexion")

verify_login()
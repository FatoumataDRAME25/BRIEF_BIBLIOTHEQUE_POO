import bcrypt
from getpass import getpass
from librarymanager import connect_to_db

connection = connect_to_db()
cursor = connection.cursor(dictionary=True)

class User:
    # def __init__(self, full_name, email, password):
    #     self.full_name = full_name
    #     self.email = email
    #     self.password = password
    
    def hash_password(self, password):
        hashed_password = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
        return hashed_password.decode()
    
    def verify_password(self, password, hashed_password):
        return bcrypt.checkpw(password.encode(), hashed_password.encode())
    
    def create_user(self):
        full_name = input('Nom complet : ')
        email = input('Email : ')

        while True:
            password = getpass('Mot de passe : ')
            confirm_password = getpass('Confirmer mot de passe : ')

            if password != confirm_password:
                print('Les mots de passe ne correspondent pas')
                continue
            
            break

        cursor.execute(""" INSERT INTO Users (fullname, email, password) VALUES (%s, %s, %s) """, (full_name, email, self.hash_password(password)))
        connection.commit()
    
    def login(self):
        email = input('Email : ')
        password = getpass('Mot de passe : ')

        cursor.execute(""" SELECT fullname, email, password FROM Users WHERE email = %s """, (email,))
        user = cursor.fetchone()

        if user is None or not self.verify_password(password, user['password']):
            print('Email ou mot de passe incorrect')
        
        print(f'Bienvenue {user['fullname']}')

    def __str__(self):
        return f'{self.full_name} - {self.email}'

member = User()
member.login()
from document import Document



class Book(Document):
    def __init__(self, title, author, type, isbn):
        super().__init__(title, author, type)
        self.isbn = isbn

    def __str__(self):
        status = 'Disponible' if self.available else 'En prêt'
        return f'Titre : {self._title} \n   Auteur : {self._author} \n   Type: {self._type} \n   Statut : {status}'

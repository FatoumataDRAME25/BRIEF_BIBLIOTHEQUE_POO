from document import Document


class Magazine(Document):
    def __str__(self):
        status = 'Disponible' if self.available else 'En pret'
        return f"Titre: {self._title} \n  Auteur : {self._author} \n   Type: {self._type} \n   Statut : {status}"

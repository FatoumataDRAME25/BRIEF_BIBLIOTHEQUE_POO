from abc import ABC, abstractmethod

class Document(ABC):
    def __init__(self, title, author, type):
        self._title = title
        self._author = author
        self._type = type
        self.__available = True
    
    @property
    def title(self):
        return self._title
    
    @property
    def author(self):
        return self._author
    
    @property
    def tyoe(self):
        return self._type
    
    @property
    def available(self):
        return self.__available
    

    def borrow(self):
        if not self.__available:
            raise PermissionError(f"{self._title} est déjà emprunté.")
        self.__available = False

   
    def return_document(self):
        if self.__available:
            raise PermissionError("Le livre n'est pas emprunté.")
        self.__available = True

    @abstractmethod
    def __str__(self) -> str:
        pass

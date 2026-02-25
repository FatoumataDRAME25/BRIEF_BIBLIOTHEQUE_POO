class Member:
    def __init__(self, full_name, phone):
        self.full_name = full_name
        self.phone = phone
        self.__borrowed_book = []
    
    @property
    def borrowed(self):
        return self.__borrowed_book
    
    def add_borrow(self, doc):
        self.__borrowed_book.append(doc)
    
    def remove_document(self, doc):
        self.__borrowed_book.remove(doc)
    
    def __str__(self):
        if not self.__borrowed_book:
            return f'{self.full_name} - Aucun emprunt en cours'
        
        else:
            
            titles = [doc.title for doc in self.__borrowed_book]
               
                
            return f'{self.full_name}:  Emprunts : \n{"\n".join(titles)}'

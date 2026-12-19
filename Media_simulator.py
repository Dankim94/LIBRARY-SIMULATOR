class Media():
    def __init__(self,titre,annee,stock):
        self.titre = titre
        self.annee = annee
        self._stock = stock

    def borrow(self):
        if (self.stock<=0):
            print("You can't borrow this media !")
        else:
            self.stock += 1
            print(f"There is now {self.stock} medias ! ")

    def give_back(self):
        self.stock += 1

class Book(Media):
    def __init__(self,titre,auteur,annee,stock):
        self.titre = titre
        self.auteur = auteur
        self.annee = annee
        self._stock = stock

    def borrow(self):
        if (self.stock<=0):
            print("You can't borrow this book !")
        else:
            self.stock += 1
            print(f"There is now {self.stock} books with this title : {self.title}! ") 


class Movie(Media):
    def __init__(self,titre,realisateur,annee,stock):
        self.titre = titre
        self.realisateur = realisateur
        self.annee = annee
        self.stock = stock

    def borrow(self):
        if (self.stock<=0):
            print("You can't borrow this movie !")
        else:
            self.stock += 1
            print(f"There is now {self.stock} movies with this title : {self.title} ! ")

class CD(Media):
    def __init__(self,titre,artiste,annee,album,stock):
        self.titre = titre
        self.artiste = artiste
        self.annee = annee
        self.album = album
        self.stock = stock

    def borrow(self):
        if (self.stock<=0):
            print("You can't borrow this CD !")
        else:
            self.stock += 1
            print(f"There is now {self.stock} CD with this title : {self.title} ! ")


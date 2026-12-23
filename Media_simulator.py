class Media():
    def __init__(self,titre,annee,stock):
        self.titre = titre
        self.annee = annee
        self._stock = stock

    def borrow(self):
        if (self._stock<=0):
            print("You can't borrow this media !")
        else:
            self._stock -= 1
            print(f"There is now {self.stock} medias ! ")

    def give_back(self):
        self._stock += 1

class Book(Media):
    def __init__(self,titre,auteur,annee,stock):
        self.titre = titre
        self.auteur = auteur
        self.annee = annee
        self._stock = stock

    def borrow(self):
        if (self._stock<=0):
            print("You can't borrow this book !")
        else:
            self._stock -= 1
            print(f"There is now {self._stock} books with this title : {self.titre}! ") 


class Movie(Media):
    def __init__(self,titre,realisateur,annee,stock):
        self.titre = titre
        self.realisateur = realisateur
        self.annee = annee
        self._stock = stock

    def borrow(self):
        if (self._stock<=0):
            print("You can't borrow this movie !")
        else:
            self._stock -= 1
            print(f"There is now {self.stock} movies with this title : {self.titre} ! ")

class CD(Media):
    def __init__(self,titre,artiste,annee,stock):
        self.titre = titre
        self.artiste = artiste
        self.annee = annee
        self._stock = stock

    def borrow(self):
        if (self._stock<=0):
            print("You can't borrow this CD !")
        else:
            self._stock -= 1
            print(f"There is now {self._stock} CD with this title : {self.titre} ! ")

class User: 
    def __init__(self,id,nom,email):
        self.id = id
        self.nom = nom
        self.email = email

    def infos(self):
        print(f"ID : {self.id}, NOM : {self.nom}, EMAIL : {self.email}")

    def borrow_user(self,media):
        pass



class Library:
    def __init__(self,nom,medias):
        self.nom = nom
        self.medias = medias

    def add(self,media = Media):
            self.medias.append(media)


    def catalogue(self):
        for media in self.medias:
                print(f"{media}")
            #
    def search_medias(self):
        recherche = input("Tapez le media que vous cherchez : ")
        if recherche in self.medias:
            print("Le média est disponible ! ")
        else:
            print("Le média n'est pas disponible !")

class Young_Library(Library):
    pass
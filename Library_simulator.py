from Media_simulator import CD,Media,Book,Movie,User,Library

book_1 = Book("L'alchimiste","Paulo Coelho",1988,5)
book_2 = Book("Power, les 48 lois du pouvoir","Robert Greene",1999,7)
book_1.borrow()
cd_1 = CD("Beautiful Mind","Rod Wave",2024,0)
cd_1.borrow()


list = [book_1.titre,cd_1.titre]
user_1 = User(9765,"Daniel","mangohdaniel26@gmail.com")
user_1.infos()
library = Library("KKINGS LIBRARY",list)
library.add(book_2.titre)
library.catalogue()
library.search_medias()
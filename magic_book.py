# class MagicBook:
#     def speak(self):    #ak pouzijeme self, ide o instancnu metodu; je to vlastn odkaz na vytvoreny objekt; musi byt vzdy na prvom mieste
#         print("Ahoj, som kuzelna kniha!")
#
# book1 = MagicBook() #realne je teraz x objekt datovehu typu kniha (Book)
# book2 = MagicBook() # x a y su dva nezavisle objekty
# # tieto knihy si ziju svojim vlastnym zivotom
#
# book1.speak() # zavolam funkciu nad objektom knihy; ked ju volam, musim vediet ake metody obsahuje
# book2.speak() # oba objekty maju rovnaku funkcionalitu, mozem tie metody volat ned objektami
#
# print("koniec")
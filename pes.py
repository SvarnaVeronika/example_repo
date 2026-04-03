class Pes:
    def __init__(self, name, race, color, age):  #konstruktor; prva metoda, ktora sa spusti pri vytvarani objektu
        self.name = name
        self.race = race
        self.color = color
        self.age = age

    def stekaj(self):
        if self.race == "Retriver":
            print(f"hafhaf, ja som {self.name}")
        elif self.race == "Buldocek":
            print(f"chrochro, ja som {self.name}")
        else:
            print(f'Haf Haf. Tu je {self.name}')

    def mavaj_chvostom(self):
        print(f"Mavam chvostom! ({self.name})")

    def pozdrav(self):
        self.stekaj()
        self.mavaj_chvostom()
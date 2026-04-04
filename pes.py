from enum import Enum

class PsiaRasa(Enum):
    RETRIEVER = "Retriever"
    BULDOCEK = "Buldocek"

class Pes:
    def __init__(self,
                 name: str,
                 race: PsiaRasa,
                 color: str,
                 age: int):  #konstruktor; prva metoda, ktora sa spusti pri vytvarani objektu
        self.name = name
        self.race = race
        self.color = color
        self.age = age
        self.full_name = self.name + str(self.race)

    def stekaj(self):
        if self.race == PsiaRasa.RETRIEVER:
            print(f"hafhaf, ja som {self.name}")
        elif self.race == PsiaRasa.BULDOCEK:
            print(f"chrochro, ja som {self.name}")
        else:
            print(f'Haf Haf. Tu je {self.name}')

    def mavaj_chvostom(self):
        print(f"Mavam chvostom! ({self.name})")

    def pozdrav(self):
        self.stekaj()
        self.mavaj_chvostom()
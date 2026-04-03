from pes import Pes

class Pan:
    def __init__(self, name: str, dogs: list):
        self.name = name
        self.dogs = dogs
        pass

    def daj_povel_pozdravu_psom(self):
        for dog in self.dogs:
            print(f"Hej pozdrav ich!!! {self.name}")
            dog.pozdrav()

    def pridaj_psa(self, pes: Pes):
        self.dogs.append(pes)
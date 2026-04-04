from pes import Pes, PsiaRasa
from pan import Pan

pes1 = Pes(name = "Ales", race = PsiaRasa.BULDOCEK, color = "Cierna", age = 11)
pes2 = Pes(name = "Peny", race = PsiaRasa.RETRIEVER, color = "Zlata", age = 6)
pes3 = Pes(name = "Carl", race = "Dalmatin", color = "Biela", age = 10)

# pes1.stekaj()   #zavola psa ktoremu sme pri priradzovani priradili meno Ales
# pes2.stekaj()   #zavola psa ktoremu sme pri priradzovani priradili meno Peny
# pes3.stekaj()   #zavola psa ktoremu sme pri priradzovani priradili meno Peny
# pes1.mavaj_chvostom()
# pes2.mavaj_chvostom()
# pes3.mavaj_chvostom()

# pes1.pozdrav()  #ked zdravi tak pes aj steka aj mava chvostom
# pes2.pozdrav()  #ked zdravi tak pes aj steka aj mava chvostom
# pes3.pozdrav()  #ked zdravi tak pes aj steka aj mava chvostom

pan1 = Pan(name = "Honza", dogs = [pes1, pes2])
pan2 = Pan(name = "Karol", dogs = [pes3])

# pan1.daj_povel_pozdravu_psom()
# pan2.daj_povel_pozdravu_psom()

# pan1.daj_povel_pozdravu_psom()
#
pes4 = Pes(name = "Jozef", race = "Dalmatin", color = "Biela", age = 10)
#
# pan1.dogs.append(pes4)
#
# pan1.daj_povel_pozdravu_psom()

pan1.pridaj_psa(pes4)
pan1.daj_povel_pozdravu_psom()


#instancia, objekt vytvoreny z nejakej triedy
# instancna premenna, taka ktora po vytvoreni patri len danemu objektu, ak jeden pes je ostrihany neznamena to, ze druhy je tiez

print("koniec")
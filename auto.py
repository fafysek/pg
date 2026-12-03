class Auto:
    def __init__(self, spz, znacka, spotreba, kapacita, palivo=0, najeto=0):
        self.spz = spz 
        self.znacka = znacka 
        self.spotreba = spotreba       # litry na 100 km
        self.kapacita = kapacita       # velikost nadrye v litrech
        self.palivo = palivo           # kolik je ted v nadrzi
        self.najeto = najeto           # najete km

    def natankuj(self, litry):
        volne_misto = self.kapacita - self.palivo
        if litry > volne_misto:
            litry = volne_misto
        self.palivo = self.palivo + litry
        print("Natankovano", litry, "l")

    def dojezd(self):
        return self.palivo / self.spotreba * 100
    def jed(self, km):
        if km > self.dojezd():
            print("Na", km, "km nemas dost paliva, dojezd je jen", round(self.dojezd()), "km")
        else:
            self.palivo = self.palivo - km * self.spotreba / 100
            self.najeto = self.najeto + km
            print("Ujeto", km, "km")

    def __str__(self):
        return f"Auto {self.znacka} ({self.spz}) ma spotrebu {self.spotreba}  l/100 km, kapacitu nadrze {self.kapacita} l, v nadrzi {self.palivo} l, najeto {self.najeto} km"


auto1 = Auto("1C2 3456", "Skoda", 6.5, 50)
print(auto1)
auto1.natankuj(80)
print("Dojezd:", round(auto1.dojezd()), "km")         
auto1.jed(300)
auto1.jed(1000)
print(auto1)


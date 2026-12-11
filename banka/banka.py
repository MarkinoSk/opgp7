from logging import raiseExceptions


class bankovy_ucet:
    poplatok = 5
    urok = 0.01

    def __init__(self,majitel , zostatok):
        self.majitel = majitel
        self.zostatok = zostatok

    def pripocitaj_urok(self,):
        self.zostatok += self.zostatok * bankovy_ucet.urok

    def odpocitaj_poplatok(self):
        self.zostatok -= bankovy_ucet.poplatok

    def vklad(self, suma):
        if suma < 0:
            raise ValueError("nemozes vyberat viac na ucte")
        self.zostatok += suma



    def vyber(self, suma):
        if suma >= self.zostatok:
            raise ValueError("nemozes vyberat viac ako mas na ucte")
        if suma < 0:
            raise ValueError("nemozes vyberat viac na ucte")
        self.zostatok -= suma
        return suma


    def __str__(self):
        return f"Ucet na meno: {self.majitel} so zostatok: {self.zostatok}"

class Banka:

    def __init__(self,nazov):
        self.nazov = nazov
        self.ucty = []

    def otvor_ucet(self,majitel):
        ucet = bankovy_ucet(majitel,0)
        self.ucty.append(ucet)

    def najdi_ucet(self,majitel):
        for ucet in self.ucty:
            if ucet.majitel == majitel:
                return ucet
        return None
    def vypis_vsetky_ucty(self):
        for ucet in self.ucty:
            print(ucet)

    def __str__ (self):
        return  f"Banka {self.nazov} s poctom uctov {len(self.ucty)}"

    def mesacna_uzavierka(self):
        for ucet in self.ucty:
            ucet.pripocitaj_urok()
            ucet.odpocitaj_poplatok()

def main():
    banka = Banka("Tatrabanka")
    banka.otvor_ucet("Havrilak")
    banka.otvor_ucet("Tkac")
    banka.najdi_ucet("Havrilak").vklad(500)
    banka.mesacna_uzavierka()
    print(banka)
    banka.vypis_vsetky_ucty()
if __name__ == "__main__":
    main()

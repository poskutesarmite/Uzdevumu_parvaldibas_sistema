# Uzdevuma klase
class Uzdevums:

    # Izveido jaunu uzdevumu
    def __init__(self, id, nosaukums, apraksts, statuss="Jauns"):
        self.id = id
        self.nosaukums = nosaukums
        self.apraksts = apraksts
        self.statuss = statuss
    # Maina uzdevuma aprakstu
    def mainit_aprakstu(self, jauns_apraksts):
        self.apraksts = jauns_apraksts
    # Maina uzdevuma statusu
    def mainit_statusu(self, jauns_statuss):
        atlauti_statusi = ["Jauns", "Procesā", "Pabeigts"]

        if jauns_statuss in atlauti_statusi:
            self.statuss = jauns_statuss
            return True

        return False

    # Parāda uzdevuma informāciju
    def __str__(self):
        return f"{self.id}: {self.nosaukums} [{self.statuss}]"
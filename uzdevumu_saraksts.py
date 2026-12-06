# Importējam Uzdevums klasi
from uzdevums import Uzdevums


# Uzdevumu saraksta klase
class UzdevumuSaraksts:

    # Izveido tukšu uzdevumu sarakstu
    def __init__(self):
        self.uzdevumi = {}
        self.nakamais_id = 1

    # Pievieno jaunu uzdevumu
    def pievienot_uzdevumu(self, nosaukums, apraksts):
        uzdevums = Uzdevums(self.nakamais_id, nosaukums, apraksts)
        self.uzdevumi[self.nakamais_id] = uzdevums
        self.nakamais_id += 1
        return uzdevums.id

    # Dzēš uzdevumu
    def dzest_uzdevumu(self, id):
        if id in self.uzdevumi:
            del self.uzdevumi[id]
            return True

        return False

    # Atrod uzdevumu pēc ID
    def atrast_uzdevumu(self, id):
        return self.uzdevumi.get(id)
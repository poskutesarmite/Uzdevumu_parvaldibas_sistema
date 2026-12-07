from uzdevums import Uzdevums

class UzdevumuSaraksts:
    def __init__(self):
        self.uzdevumi = {}
        self.nakamais_id = 1
        self.dzesto_vesture = []

    def pievienot_uzdevumu(self, nosaukums, apraksts, termins=None):
        uzdevums = Uzdevums(self.nakamais_id, nosaukums, apraksts, termins)
        self.uzdevumi[self.nakamais_id] = uzdevums
        self.nakamais_id += 1
        return uzdevums.id

    def dzest_uzdevumu(self, id):
        if id in self.uzdevumi:
            dzestais_uzdevums = self.uzdevumi.pop(id)
            self.dzesto_vesture.append(dzestais_uzdevums)
            return True
        return False

    def atsaukt_dzesanu(self):
        if not self.dzesto_vesture:
            return None
        atjaunotais = self.dzesto_vesture.pop()
        self.uzdevumi[atjaunotais.id] = atjaunotais
        return atjaunotais

    def iegut_uzdevumu(self, id):
        return self.uzdevumi.get(id)

    def iegut_statistiku(self):
        aktivi = 0
        pabeigti = 0
        for uzdevums in self.uzdevumi.values():
            if uzdevums.statuss == "Pabeigts":
                pabeigti += 1
            else:
                aktivi += 1
        return aktivi, pabeigti

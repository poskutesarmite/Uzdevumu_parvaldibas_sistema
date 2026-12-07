import json
import os
from uzdevums import Uzdevums

class UzdevumuSaraksts:
    def __init__(self, faila_nosaukums="uzdevumi_dati.json"):
        self.faila_nosaukums = faila_nosaukums
        self.uzdevumi = {}
        self.nakamais_id = 1
        self.dzesto_vesture = []
        self.ieladet_no_faila()

    def saglabat_faila(self):
        dati = [u.uz_vardnicu() for u in self.uzdevumi.values()]
        with open(self.faila_nosaukums, "w", encoding="utf-8") as f:
            json.dump(dati, f, ensure_ascii=False, indent=2)

    def ieladet_no_faila(self):
        if not os.path.exists(self.faila_nosaukums):
            return
        try:
            with open(self.faila_nosaukums, "r", encoding="utf-8") as f:
                dati = json.load(f)
            for vienums in dati:
                uzdevums = Uzdevums.no_vardnicas(vienums)
                self.uzdevumi[uzdevums.id] = uzdevums
            if self.uzdevumi:
                self.nakamais_id = max(self.uzdevumi.keys()) + 1
        except (json.JSONDecodeError, KeyError):
            self.uzdevumi = {}

    def pievienot_uzdevumu(self, nosaukums, apraksts, termins=None):
        uzdevums = Uzdevums(self.nakamais_id, nosaukums, apraksts, termins)
        self.uzdevumi[self.nakamais_id] = uzdevums
        self.nakamais_id += 1
        self.saglabat_faila()
        return uzdevums.id

    def mainit_uzdevuma_statusu(self, id, jauns_statuss):
        uzdevums = self.uzdevumi.get(id)
        if uzdevums and uzdevums.mainit_statusu(jauns_statuss):
            self.saglabat_faila()
            return True
        return False

    def atjaunot_uzdevuma_terminu(self, id, jauns_termins):
        uzdevums = self.uzdevumi.get(id)
        if uzdevums:
            uzdevums.atjaunot_terminu(jauns_termins)
            self.saglabat_faila()
            return True
        return False

    def dzest_uzdevumu(self, id):
        if id in self.uzdevumi:
            dzestais_uzdevums = self.uzdevumi.pop(id)
            self.dzesto_vesture.append(dzestais_uzdevums)
            self.saglabat_faila()
            return True
        return False

    def atsaukt_dzesanu(self):
        if not self.dzesto_vesture:
            return None
        atjaunotais = self.dzesto_vesture.pop()
        self.uzdevumi[atjaunotais.id] = atjaunotais
        self.saglabat_faila()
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

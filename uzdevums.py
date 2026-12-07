# uzdevuma klase
class Uzdevums:
    # konstruktors
    def __init__(self, id, nosaukums, apraksts, termins=None):
        self.id = id
        self.nosaukums = nosaukums
        self.apraksts = apraksts
        self.termins = termins
        self.statuss = "Jauns"

    def atjaunot_terminu(self, jauns_termins):
        self.termins = jauns_termins

    def mainit_statusu(self, jauns_statuss):
        if jauns_statuss in ["Jauns", "Procesā", "Pabeigts"]:
            self.statuss = jauns_statuss
            return True
        else:
            return False

    def formatet_statusu(self):
        ikonas = {"Jauns": "[JAUNS]", "Procesā": "[PROCESĀ]", "Pabeigts": "[PABEIGTS]"}
        return f"{ikonas.get(self.statuss, '')} {self.statuss}"

    def __str__(self):
        return f"#{self.id} {self.nosaukums} - {self.formatet_statusu()} (Termiņš: {self.termins or 'Nav norādīts'})"

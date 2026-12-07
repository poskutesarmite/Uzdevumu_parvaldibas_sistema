class Uzdevums:
    def __init__(self, id, nosaukums, apraksts, termins=None, statuss="Jauns"):
        self.id = id
        self.nosaukums = nosaukums
        self.apraksts = apraksts
        self.termins = termins
        self.statuss = statuss

    def atjaunot_terminu(self, jauns_termins):
        self.termins = jauns_termins

    def mainit_statusu(self, jauns_statuss):
        if jauns_statuss in ["Jauns", "Procesā", "Pabeigts"]:
            self.statuss = jauns_statuss
            return True
        return False

    def formatet_statusu(self):
        ikonas = {"Jauns": "[JAUNS]", "Procesā": "[PROCESĀ]", "Pabeigts": "[PABEIGTS]"}
        return f"{ikonas.get(self.statuss, '')} {self.statuss}"

    def uz_vardnicu(self):
        return {
            "id": self.id,
            "nosaukums": self.nosaukums,
            "apraksts": self.apraksts,
            "termins": self.termins,
            "statuss": self.statuss
        }

    @classmethod
    def no_vardnicas(cls, dati):
        return cls(
            id=dati["id"],
            nosaukums=dati["nosaukums"],
            apraksts=dati["apraksts"],
            termins=dati.get("termins"),
            statuss=dati.get("statuss", "Jauns")
        )

    def __str__(self):
        return f"#{self.id} {self.nosaukums} - {self.formatet_statusu()} (Termiņš: {self.termins or 'Nav norādīts'})"

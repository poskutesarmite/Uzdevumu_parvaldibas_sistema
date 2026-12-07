import os
import unittest
from uzdevumu_saraksts import UzdevumuSaraksts

class TestUzdevumuSistema(unittest.TestCase):
    def setUp(self):
        self.test_fails = "test_uzdevumi_tmp.json"
        if os.path.exists(self.test_fails):
            os.remove(self.test_fails)
        self.saraksts = UzdevumuSaraksts(faila_nosaukums=self.test_fails)
        self.id1 = self.saraksts.pievienot_uzdevumu("Sagatavot prezentāciju", "Gitflow shēma", "15.12.2026")
        self.id2 = self.saraksts.pievienot_uzdevumu("Pārbaudīt kodu", "Code review", "16.12.2026")

    def tearDown(self):
        if os.path.exists(self.test_fails):
            os.remove(self.test_fails)

    def test_statistika_un_statuss(self):
        self.assertTrue(self.saraksts.mainit_uzdevuma_statusu(self.id1, "Pabeigts"))
        aktivi, pabeigti = self.saraksts.iegut_statistiku()
        self.assertEqual(aktivi, 1)
        self.assertEqual(pabeigti, 1)

    def test_dzesana_un_undo(self):
        self.assertTrue(self.saraksts.dzest_uzdevumu(self.id2))
        self.assertIsNone(self.saraksts.iegut_uzdevumu(self.id2))
        atjaunotais = self.saraksts.atsaukt_dzesanu()
        self.assertIsNotNone(atjaunotais)
        self.assertEqual(atjaunotais.nosaukums, "Pārbaudīt kodu")

    def test_json_saglabasana_un_ielade(self):
        otrs_saraksts = UzdevumuSaraksts(faila_nosaukums=self.test_fails)
        self.assertEqual(len(otrs_saraksts.uzdevumi), 2)
        self.assertEqual(otrs_saraksts.iegut_uzdevumu(self.id1).nosaukums, "Sagatavot prezentāciju")

if __name__ == "__main__":
    unittest.main()

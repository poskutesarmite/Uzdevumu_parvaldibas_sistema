# Uzdevumu_parvaldibas_sistema

## Projekta apraksts
Uzdevumu uzskaites sistēma Python valodā ar datu saglabāšanu JSON formātā un automatizētiem vienībtestiem. Projekta mērķis ir izveidot drošu, ērti lietojamu un pārskatāmu komandrindas sistēmu ikdienas uzdevumu pārvaldīšanai komandas darbā.

## Komandas dalībnieki un darbu sadalījums
* **1. Guntis Šenvalds (`gsenvalds4D`) — projekta arhitektūra, galvenā funkcionalitāte un testēšana:**
  * 1. uzdevums — UI/UX uzlabojumi un tumšais režīms (*Dark Mode*) (`feature/ui-uzlabojumi`).
  * 3. uzdevums — Dzēsto uzdevumu atjaunošanas (*Undo*) funkcionalitāte (`feature/undo-dzesana`).
  * **Papildu tehniskie uzlabojumi:** Datu saglabāšana JSON failā, lietotāja ievades kļūdu apstrāde (`try-except`), vienībtesti (`unittest`), GitHub Actions CI darbplūsma un projekta dokumentācija.
* **2. Sarmīte Poškute (`poskutesarmite`):**
  * 2. uzdevums — Uzdevumu aprakstu pievienošana (`feature/uzdevuma-apraksts`).
  * 4. uzdevums — Aktīvo un izpildīto uzdevumu statistika (`feature/uzdevumu-statistika`).

## Sistēmas funkcijas
* Uzdevumu pievienošana ar nosaukumu, aprakstu un izpildes termiņu.
* Automātiska datu saglabāšana un ielāde JSON failā (`uzdevumi_dati.json`).
* Uzdevumu apskatīšana un statusa maiņa (`Jauns`, `Procesā`, `Pabeigts`).
* Uzdevumu dzēšana un pēdējā dzēstā uzdevuma atjaunošana (*Undo*).
* Aktīvo un pabeigto uzdevumu statistika.
* Konsoles UI dizaina režīmu pārslēgšana (*Dark Mode* / *Light Mode*) un ievades kļūdu apstrāde.

## Projekta struktūra
* `main.py` — programmas galvenā lietotāja izvēlne, dizaina režīmi un ievades/izvades validācija.
* `uzdevums.py` — klase `Uzdevums` viena uzdevuma datu, statusa un JSON serializācijas pārvaldībai.
* `uzdevumu_saraksts.py` — klase `UzdevumuSaraksts` uzdevumu krātuvei, JSON failu apstrādei, statistikai un *Undo* vēsturei.
* `test_uzdevumi.py` — automātiskie vienībtesti (`unittest`) sistēmas funkcionalitātes pārbaudei.
* `.github/workflows/tests.yml` — GitHub Actions CI konfigurācija automātiskai testu palaišanai.
* `README.md` — projekta apraksts, darbu dalījums un Git zaru stratēģija.

## Izmantotās tehnoloģijas
* Python 3 (`json`, `unittest`)
* Git un GitHub (Gitflow, Pull Requests, Code Review, GitHub Actions CI)

## Zaru stratēģija un tās pamatojums
Projektā izmantojam **Gitflow** principus:
* `main` — galvenais stabilais zars.
* `develop` — kopējais izstrādes zars.
* `feature/<funkcija>` — atsevišķs zars katra komandas dalībnieka uzdevumam un uzlabojumiem.

**Stratēģijas pamatojums:**
1. Katrs dalībnieks izstrādā savu uzdevumu izolētā `feature` zarā, nesabojot `main` zara koda integritāti.
2. Kods pirms apvienošanas tiek pārbaudīts ar *Pull Request*, *Code Review* un automātiskajiem vienībtestiem, ļaujot droši atrisināt sapludināšanas konfliktus.

## Programmas palaišana un testēšana
* **Programmas palaišana:** `python main.py`
* **Automātisko vienībtestu palaišana:** `python -m unittest discover -v`

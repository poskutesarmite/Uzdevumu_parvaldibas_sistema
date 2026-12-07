# Uzdevumu_parvaldibas_sistema

## Projekta apraksts
Uzdevumu uzskaites sistēma Python valodā. Projekta mērķis ir izveidot vienkāršu un pārskatāmu komandrindas sistēmu ikdienas uzdevumu pārvaldīšanai komandas darbā.

## Komandas dalībnieki un darbu sadalījums
* **Sarmīte Poškute:**
  * 2. uzdevums — Uzdevumu aprakstu pievienošana (`feature/uzdevuma-apraksts`).
  * 4. uzdevums — Aktīvo un izpildīto uzdevumu statistika (`feature/uzdevumu-statistika`).
* **Guntis Šenvalds:**
  * 1. uzdevums — UI/UX uzlabojumi un tumšais režīms (*Dark Mode*) (`feature/ui-uzlabojumi`).
  * 3. uzdevums — Dzēsto uzdevumu atjaunošanas (*Undo*) funkcionalitāte (`feature/undo-dzesana`).

## Sistēmas funkcijas
* Uzdevumu pievienošana ar nosaukumu, aprakstu un izpildes termiņu.
* Uzdevumu apskatīšana un statusa maiņa (`Jauns`, `Procesā`, `Pabeigts`).
* Uzdevumu dzēšana un pēdējā dzēstā uzdevuma atjaunošana (*Undo*).
* Aktīvo un pabeigto uzdevumu statistika.
* Konsoles UI dizaina režīmu pārslēgšana (*Dark Mode* / *Light Mode*).

## Projekta struktūra
* `main.py` — programmas galvenā lietotāja izvēlne un ievades/izvades loģika.
* `uzdevums.py` — klase `Uzdevums` viena uzdevuma datu un statusa pārvaldībai.
* `uzdevumu_saraksts.py` — klase `UzdevumuSaraksts` uzdevumu krātuvei, statistikai un *Undo* vēsturei.
* `README.md` — projekta apraksts, darbu dalījums un Git zaru stratēģija.

## Izmantotās tehnoloģijas
* Python 3
* Git
* GitHub

## Zaru stratēģija un tās pamatojums
Projektā izmantojam **Gitflow** principus:
* `main` — galvenais stabilais zars.
* `develop` — kopējais izstrādes zars.
* `feature/<funkcija>` — atsevišķs zars katra komandas dalībnieka uzdevumam.

**Stratēģijas pamatojums:**
1. Katrs dalībnieks izstrādā savu uzdevumu izolētā `feature` zarā, nesabojājot `main` zara koda integritāti.
2. Kods pirms apvienošanas tiek pārbaudīts ar *Pull Request* un *Code Review*, ļaujot komandai savlaicīgi ieteikt uzlabojumus un droši atrisināt sapludināšanas konfliktus.

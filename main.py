from uzdevumu_saraksts import UzdevumuSaraksts

DARK_THEME = {
    "accent": "\033[96m",
    "text": "\033[97m",
    "success": "\033[92m",
    "warn": "\033[93m",
    "reset": "\033[0m"
}

LIGHT_THEME = {
    "accent": "\033[34m",
    "text": "\033[30m",
    "success": "\033[32m",
    "warn": "\033[33m",
    "reset": "\033[0m"
}

def nolasit_id(teksts, warn_color, reset_color):
    try:
        return int(input(teksts))
    except ValueError:
        print(f"{warn_color}Kļūda: uzdevuma ID jābūt veselam skaitlim!{reset_color}")
        return None

saraksts = UzdevumuSaraksts()
dark_mode = True

while True:
    t = DARK_THEME if dark_mode else LIGHT_THEME
    rezims = "DARK MODE" if dark_mode else "LIGHT MODE"

    print(f"\n{t['accent']}============================================{t['reset']}")
    print(f"{t['accent']}  UZDEVUMU PĀRVALDĪBAS SISTĒMA [{rezims}]{t['reset']}")
    print(f"{t['accent']}============================================{t['reset']}")
    print("1 - Pievienot jaunu uzdevumu")
    print("2 - Apskatīt visus uzdevumus un statistiku")
    print("3 - Mainīt uzdevuma statusu")
    print("4 - Atjaunot izpildes termiņu")
    print("5 - Dzēst uzdevumu")
    print("6 - Atsaukt pēdējo dzēšanu (Undo)")
    print("7 - Pārslēgt dizaina režīmu (Dark / Light Mode)")
    print("0 - Iziet")

    darbiba = input(f"\n{t['accent']}Izvēlies darbību: {t['reset']}")

    if darbiba == "1":
        nosaukums = input("Ievadi uzdevuma nosaukumu: ").strip()
        if not nosaukums:
            print(f"{t['warn']}Uzdevuma nosaukums nevar būt tukšs!{t['reset']}")
            continue
        apraksts = input("Ievadi uzdevuma aprakstu: ")
        termins = input("Ievadi izpildes termiņu: ")
        uid = saraksts.pievienot_uzdevumu(nosaukums, apraksts, termins)
        print(f"{t['success']}Uzdevums #{uid} veiksmīgi pievienots un saglabāts!{t['reset']}")

    elif darbiba == "2":
        print(f"\n{t['accent']}--- VISI UZDEVUMI ---{t['reset']}")
        if not saraksts.uzdevumi:
            print("Saraksts šobrīd ir tukšs.")
        for uzdevums in saraksts.uzdevumi.values():
            print(uzdevums)
            print(f"   Apraksts: {uzdevums.apraksts}")

        aktivi, pabeigti = saraksts.iegut_statistiku()
        print(f"\n{t['accent']}--- STATISTIKA ---{t['reset']}")
        print(f"Aktīvie uzdevumi: {aktivi} | Pabeigtie uzdevumi: {pabeigti}")

    elif darbiba == "3":
        uid = nolasit_id("Ievadi uzdevuma ID: ", t['warn'], t['reset'])
        if uid is not None:
            if saraksts.iegut_uzdevumu(uid):
                print("1 - Jauns | 2 - Procesā | 3 - Pabeigts")
                izvele = input("Izvēlies statusu: ")
                statusi = {"1": "Jauns", "2": "Procesā", "3": "Pabeigts"}
                if izvele in statusi and saraksts.mainit_uzdevuma_statusu(uid, statusi[izvele]):
                    print(f"{t['success']}Statuss atjaunināts un saglabāts!{t['reset']}")
                else:
                    print(f"{t['warn']}Nederīga statusa izvēle.{t['reset']}")
            else:
                print(f"{t['warn']}Uzdevums netika atrasts.{t['reset']}")

    elif darbiba == "4":
        uid = nolasit_id("Ievadi uzdevuma ID: ", t['warn'], t['reset'])
        if uid is not None:
            if saraksts.iegut_uzdevumu(uid):
                jauns_termins = input("Ievadi jauno termiņu: ")
                saraksts.atjaunot_uzdevuma_terminu(uid, jauns_termins)
                print(f"{t['success']}Termiņš atjaunināts un saglabāts!{t['reset']}")
            else:
                print(f"{t['warn']}Uzdevums netika atrasts.{t['reset']}")

    elif darbiba == "5":
        uid = nolasit_id("Dzēšamā uzdevuma ID: ", t['warn'], t['reset'])
        if uid is not None:
            if saraksts.dzest_uzdevumu(uid):
                print(f"{t['success']}Uzdevums izdzēsts (var atsaukt ar izvēlni 6).{t['reset']}")
            else:
                print(f"{t['warn']}Uzdevums netika atrasts.{t['reset']}")

    elif darbiba == "6":
        atjaunotais = saraksts.atsaukt_dzesanu()
        if atjaunotais:
            print(f"{t['success']}Atjaunots uzdevums: #{atjaunotais.id} {atjaunotais.nosaukums}{t['reset']}")
        else:
            print(f"{t['warn']}Nav izdzēstu uzdevumu, ko atsaukt.{t['reset']}")

    elif darbiba == "7":
        dark_mode = not dark_mode
        print(f"{t['success']}Dizaina režīms nomainīts!{t['reset']}")

    elif darbiba == "0":
        print("Programma pabeigta.")
        break

    else:
        print(f"{t['warn']}Nezināma izvēle, mēģini vēlreiz.{t['reset']}")

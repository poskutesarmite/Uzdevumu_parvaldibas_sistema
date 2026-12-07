from uzdevumu_saraksts import UzdevumuSaraksts

saraksts = UzdevumuSaraksts()

while True:
    print("\n--- UZDEVUMU PĀRVALDĪBAS SISTĒMA ---")
    print("1 - Pievienot uzdevumu")
    print("2 - Apskatīt uzdevumus un statistiku")
    print("3 - Dzēst uzdevumu")
    print("4 - Atsaukt pēdējo dzēšanu (Undo)")
    print("0 - Iziet")

    darbiba = input("Izvēlies darbību: ")

    if darbiba == "1":
        nosaukums = input("Nosaukums: ")
        apraksts = input("Apraksts: ")
        termins = input("Termiņš: ")
        uid = saraksts.pievienot_uzdevumu(nosaukums, apraksts, termins)
        print(f"Uzdevums #{uid} pievienots.")
    elif darbiba == "2":
        for u in saraksts.uzdevumi.values():
            print(u, "-", u.apraksts)
        aktivi, pabeigti = saraksts.iegut_statistiku()
        print(f"Aktīvie: {aktivi} | Pabeigtie: {pabeigti}")
    elif darbiba == "3":
        uid = int(input("Dzēšamā uzdevuma ID: "))
        if saraksts.dzest_uzdevumu(uid):
            print("Uzdevums izdzēsts (var atsaukt ar izvēlni 4).")
        else:
            print("Uzdevums nav atrasts.")
    elif darbiba == "4":
        atjaunotais = saraksts.atsaukt_dzesanu()
        if atjaunotais:
            print(f"Atjaunots uzdevums: #{atjaunotais.id} {atjaunotais.nosaukums}")
        else:
            print("Nav izdzēstu uzdevumu, ko atsaukt.")
    elif darbiba == "0":
        break

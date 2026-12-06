# Importējam uzdevumu saraksta klasi
from uzdevumu_saraksts import UzdevumuSaraksts


# Izveidojam jaunu uzdevumu sarakstu
saraksts = UzdevumuSaraksts()


# Lietotājs ievada uzdevuma nosaukumu
nosaukums = input("Ievadi uzdevuma nosaukumu: ")

# Lietotājs ievada uzdevuma aprakstu
apraksts = input("Ievadi uzdevuma aprakstu: ")

# Pievienojam jaunu uzdevumu sarakstam
uzdevuma_id = saraksts.pievienot_uzdevumu(nosaukums, apraksts)


# Atrodam pievienoto uzdevumu
uzdevums = saraksts.atrast_uzdevumu(uzdevuma_id)

# Lietotājs var mainīt uzdevuma aprakstu
jauns_apraksts = input("Ievadi jauno uzdevuma aprakstu: ")
uzdevums.mainit_aprakstu(jauns_apraksts)


# Lietotājs ievada uzdevuma statusu
print("Izvēlies uzdevuma statusu:")
print("1 - Jauns")
print("2 - Procesā")
print("3 - Pabeigts")

izvele = input("Ievadi izvēli (1, 2 vai 3): ")

if izvele == "1":
    uzdevums.mainit_statusu("Jauns")
elif izvele == "2":
    uzdevums.mainit_statusu("Procesā")
elif izvele == "3":
    uzdevums.mainit_statusu("Pabeigts")
else:
    print("Nepareiza izvēle. Saglabāts statuss: Jauns")


# Parādām uzdevumu
print("\nMani uzdevumi:")

for uzdevums in saraksts.uzdevumi.values():
    print(uzdevums)
    print("Apraksts:", uzdevums.apraksts)


# Aprēķinām uzdevumu statistiku
aktivi, pabeigti = saraksts.iegut_statistiku()

# Parādām statistiku
print("\nUzdevumu statistika:")
print("Aktīvie uzdevumi:", aktivi)
print("Pabeigtie uzdevumi:", pabeigti)
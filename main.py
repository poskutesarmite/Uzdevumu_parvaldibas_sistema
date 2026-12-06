# Importējam uzdevumu saraksta klasi
from uzdevumu_saraksts import UzdevumuSaraksts


# Izveidojam uzdevumu sarakstu
saraksts = UzdevumuSaraksts()

# Lietotājs ievada uzdevuma nosaukumu
nosaukums = input("Ievadi uzdevuma nosaukumu: ")

# Lietotājs ievada uzdevuma aprakstu
apraksts = input("Ievadi uzdevuma aprakstu: ")

# Pievienojam uzdevumu sarakstam
saraksts.pievienot_uzdevumu(nosaukums, apraksts)
# Mainām pievienotā uzdevuma aprakstu
uzdevums = saraksts.atrast_uzdevumu(1)

jauns_apraksts = input("Ievadi jauno uzdevuma aprakstu: ")

uzdevums.mainit_aprakstu(jauns_apraksts)
# Parādām pievienotos uzdevumus
print("\nMani uzdevumi:")

for uzdevums in saraksts.uzdevumi.values():
    print(uzdevums)
    print("Apraksts:", uzdevums.apraksts)
# Parādām uzdevumu statistiku
aktivi, pabeigti = saraksts.iegut_statistiku()

print("\nUzdevumu statistika:")
print("Aktīvie uzdevumi:", aktivi)
print("Pabeigtie uzdevumi:", pabeigti)
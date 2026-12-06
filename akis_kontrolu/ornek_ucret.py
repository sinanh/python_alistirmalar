"""Yaşa göre bilet ücreti: 18 yaş altı 2 lira, 65 yaş altı 3 lira,
65 ve üstü ücretsiz."""

yas = int(input("Yaşınızı girin: "))

if yas < 18:
    print("2 lira")
elif yas < 65:
    print("3 lira")
else:
    print("Ücretsiz")

print("Program bitti.")

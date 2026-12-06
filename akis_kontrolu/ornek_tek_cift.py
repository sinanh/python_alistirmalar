"""Girilen sayının tek mi çift mi olduğunu söyler.

% (mod) operatörü bölümden kalanı verir. Çift sayıların 2'ye bölümünden
kalan 0'dır.
"""

sayi = int(input("Bir tam sayı girin: "))

if sayi % 2 == 0:
    print("Çift sayı")
else:
    print("Tek sayı")

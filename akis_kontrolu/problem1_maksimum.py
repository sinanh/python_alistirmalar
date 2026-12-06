"""Problem 1 - Maksimum: üç sayının en büyüğünü bulur.

İki çözüm: if bloğu ile ve max() fonksiyonu ile.
"""

a = float(input("1. sayı: "))
b = float(input("2. sayı: "))
c = float(input("3. sayı: "))

# Çözüm 1: if bloğu
if a >= b and a >= c:
    en_buyuk = a
elif b >= c:
    en_buyuk = b
else:
    en_buyuk = c
print("En büyük sayı (if):", en_buyuk)

# Çözüm 2: max() fonksiyonu
print("En büyük sayı (max):", max(a, b, c))

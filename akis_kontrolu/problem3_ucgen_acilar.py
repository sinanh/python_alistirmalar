"""Problem 3 - Üçgen Açılar: üç açıyla üçgen çizilip çizilemeyeceğini söyler.

Bir üçgenin iç açıları toplamı 180 derecedir ve her açı 0'dan büyüktür.
"""

a = float(input("1. açı: "))
b = float(input("2. açı: "))
c = float(input("3. açı: "))

if a > 0 and b > 0 and c > 0 and a + b + c == 180:
    print("Bu açılarla üçgen çizilebilir.")
else:
    print("Bu açılarla üçgen çizilemez.")

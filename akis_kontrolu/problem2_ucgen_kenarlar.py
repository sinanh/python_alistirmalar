"""Problem 2 - Üçgen Kenarlar: üç kenar uzunluğuyla üçgen çizilip
çizilemeyeceğini söyler.

Üçgen eşitsizliği: herhangi iki kenarın toplamı, üçüncü kenardan büyük olmalı.
Kenarlar pozitif olmalıdır.
"""

a = float(input("1. kenar: "))
b = float(input("2. kenar: "))
c = float(input("3. kenar: "))

if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
    print("Bu kenarlarla üçgen çizilebilir.")
else:
    print("Bu kenarlarla üçgen çizilemez.")

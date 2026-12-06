"""FizzBuzz: 3'e bölünürse Fizz, 5'e bölünürse Buzz, ikisine de bölünürse
FizzBuzz yazar. Hiçbirine bölünmüyorsa sayının kendisini yazar.

Sıra önemlidir: 15 kontrolü (ya da "hem 3 hem 5") en başta olmalı, yoksa
15 için sadece "Fizz" yazılırdı.
"""

sayi = int(input("Bir tam sayı girin: "))

if sayi % 15 == 0:
    print("FizzBuzz")
elif sayi % 3 == 0:
    print("Fizz")
elif sayi % 5 == 0:
    print("Buzz")
else:
    print(sayi)

"""Dört kenar uzunluğuna göre şeklin kare ya da dikdörtgen olup olmadığını
söyler.

Dikdörtgen: kenarlar sıralanınca ilk ikisi ve son ikisi birbirine eşit olur.
Kare: dört kenar da eşittir (kare özel bir dikdörtgendir).
"""

sekil = input("Hangi şekli kontrol edelim? (1-Dikdörtgen, 2-Kare): ").strip()

if sekil not in ("1", "2"):
    print("Geçersiz seçim, lütfen 1 ya da 2 girin.")
else:
    kenarlar = [int(input(f"{i}. kenar: ")) for i in range(1, 5)]
    kenarlar.sort()
    a, b, c, d = kenarlar

    if a <= 0:
        print("Kenar uzunlukları pozitif olmalıdır.")
    elif sekil == "2":
        if a == b == c == d:
            print("Bu bir karedir.")
        else:
            print("Bu bir kare değildir.")
    else:
        if a == b and c == d:
            print("Bu bir dikdörtgendir.")
        else:
            print("Bu bir dikdörtgen değildir.")

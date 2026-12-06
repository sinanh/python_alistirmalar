"""Problem 1 - Taş Makas Kağıt: kullanıcı ile bilgisayar karşılaşır."""

import random

# Sıra önemli: her eleman kendinden sonrakini yener (sonuncu da ilkini).
# kağıt taşı, taş makası, makas kağıdı yener.
SECENEKLER = ["kağıt", "taş", "makas"]


def kucult(metin):
    """Türkçe büyük harfleri (I, İ) doğru küçültüp boşlukları temizler."""
    return metin.replace("I", "ı").replace("İ", "i").lower().strip()


bilgisayar = random.randint(0, 2)

kullanici_secimi = kucult(input("(Taş, Kağıt, Makas): "))
while kullanici_secimi not in SECENEKLER:
    print("Geçersiz seçim, tekrar deneyin.")
    kullanici_secimi = kucult(input("(Taş, Kağıt, Makas): "))

kullanici = SECENEKLER.index(kullanici_secimi)
ozet = f"bilgisayar: {SECENEKLER[bilgisayar]}, siz: {SECENEKLER[kullanici]}"

if kullanici == bilgisayar:
    print(ozet, "- berabere")
elif (kullanici + 1) % len(SECENEKLER) == bilgisayar:
    print(ozet, "- kazandınız")
else:
    print(ozet, "- bilgisayar kazandı")

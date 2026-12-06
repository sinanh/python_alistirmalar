"""Problem 3 - Şifre Üretici: kelime + doğum yılının son 2 hanesi."""

kelime = input("Bir kelime giriniz: ").strip()
dogum_yili = input("Doğum tarihinizi giriniz: ").strip()

# Yıl metin olarak alındığı için dilimleme ile son iki hane [-2:] alınır.
sifre = kelime + dogum_yili[-2:]

print(f"Şifreniz {sifre} olarak belirlendi.")

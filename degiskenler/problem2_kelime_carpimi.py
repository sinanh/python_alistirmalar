"""Problem 2 - Kelime Çarpımı: kelimeyi girilen sayı kadar tekrar yazar."""

kelime = input("Bir kelime giriniz: ")
tekrar = int(input("Kelimenin kaç kere tekrar edeceğini giriniz: "))

# str * int, metni o kadar kez arka arkaya ekler.
print(kelime * tekrar)

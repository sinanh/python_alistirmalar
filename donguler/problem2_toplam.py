"""Problem 2 - 1'den N'e kadar toplam (formül kullanmadan)."""

n = int(input("N sayısını girin: "))

toplam = 0
for sayi in range(1, n + 1):  # range'in sonu dahil olmadığı için n + 1
    toplam += sayi

print(f"1'den {n}'e kadar toplam: {toplam}")

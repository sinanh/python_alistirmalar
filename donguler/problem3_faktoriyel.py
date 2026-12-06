"""Problem 3 - Faktöriyel: N! hesaplar."""

n = int(input("N sayısını girin: "))

if n < 0:
    print("Negatif sayıların faktöriyeli tanımsızdır.")
else:
    faktoriyel = 1  # 0! = 1 olduğu için döngüye girmeyen durum da doğru çıkar
    for sayi in range(2, n + 1):
        faktoriyel *= sayi
    print(f"{n}! = {faktoriyel}")

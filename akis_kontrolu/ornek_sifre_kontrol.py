"""if / else örneği: şifre kontrolü."""

SIFRE = "safak"

girilen_sifre = input("Şifrenizi girin: ")

if girilen_sifre == SIFRE:
    print("Şifreniz doğrudur.")
else:
    print("Şifre yanlış.")

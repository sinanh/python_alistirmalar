"""Boolean örneği: girilen şifre gerçek şifreye eşit mi?

== operatörü True veya False (bool) değeri üretir.
"""

SIFRE = "şafak"

girilen_sifre = input("Şifrenizi girin: ")
esit_mi = girilen_sifre == SIFRE

print("Girilen şifre gerçek şifreye eşit mi:", esit_mi)

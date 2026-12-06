"""Problem 1 - Yaş Bulma: doğum yılından 2019 itibariyle yaşı hesaplar."""

YIL = 2019  # Güncel yıl için: import datetime; YIL = datetime.date.today().year

dogum_yili = int(input("Doğum tarihinizi giriniz: "))

print(f"{YIL} itibariyle {YIL - dogum_yili} yaşındasınız")

# Akış Kontrolü

**Konular:** `if` / `elif` / `else`, karşılaştırma operatörleri (`==`, `<`, `>=` ...), mantık operatörleri (`and`, `or`, `not`), `%` operatörü.

## Problemler

### Problem 1 - Maksimum

Program kullanıcıdan 3 sayı alır ve bunların en büyüğünü ekrana yazar.

* Önce `if` blokları ile çözmeye çalışın.
* Sonra `max()` fonksiyonu ile çözün.

**Örnek Çalıştırma**
```
1. sayı: 3
2. sayı: 9
3. sayı: 5
En büyük sayı (if): 9.0
En büyük sayı (max): 9.0
```

Çözüm: [`problem1_maksimum.py`](problem1_maksimum.py)

---

### Problem 2 - Üçgen Kenarlar

Program kullanıcıdan üç kenar uzunluğu alır ve bu üç sayı ile bir üçgen çizilip çizilemeyeceğini söyler.
Bir üçgende herhangi iki kenarın uzunlukları toplamı, üçüncü kenardan büyük olmalıdır.

**Örnek Çalıştırma 1**
```
1. kenar: 3
2. kenar: 4
3. kenar: 5
Bu kenarlarla üçgen çizilebilir.
```

**Örnek Çalıştırma 2**
```
1. kenar: 1
2. kenar: 2
3. kenar: 3
Bu kenarlarla üçgen çizilemez.
```

> 💡 Üç koşulun **hepsi** doğru olmalı: `and` kullanın. Kenarların pozitif olduğunu da kontrol etmeyi unutmayın.

Çözüm: [`problem2_ucgen_kenarlar.py`](problem2_ucgen_kenarlar.py)

---

### Problem 3 - Üçgen Açılar

Program kullanıcıdan üç açı alır ve bu üç açı ile bir üçgen çizilip çizilemeyeceğini söyler.
Bir üçgenin iç açıları toplamı 180 derecedir.

**Örnek Çalıştırma 1**
```
1. açı: 60
2. açı: 60
3. açı: 60
Bu açılarla üçgen çizilebilir.
```

**Örnek Çalıştırma 2**
```
1. açı: 90
2. açı: 90
3. açı: 10
Bu açılarla üçgen çizilemez.
```

Çözüm: [`problem3_ucgen_acilar.py`](problem3_ucgen_acilar.py)

---

## Ders Örnekleri

Derste işlenen küçük örnekler:

| Dosya | Ne gösteriyor? |
|---|---|
| [`ornek_boolean.py`](ornek_boolean.py) | `==` ile `True` / `False` üretmek |
| [`ornek_sifre_kontrol.py`](ornek_sifre_kontrol.py) | `if` / `else` |
| [`ornek_tek_cift.py`](ornek_tek_cift.py) | `%` (mod) operatörü |
| [`ornek_ucret.py`](ornek_ucret.py) | `if` / `elif` / `else` zinciri |
| [`ornek_fizz_buzz.py`](ornek_fizz_buzz.py) | Koşul sırasının önemi |
| [`ornek_kare_dikdortgen.py`](ornek_kare_dikdortgen.py) | Birden fazla koşulu birleştirmek |

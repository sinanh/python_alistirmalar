# Döngüler

**Konular:** `for`, `while`, `range()`, `random` modülü, liste.

## Problem 1 - Taş Makas Kağıt

Taş, Makas, Kağıt oyununu kodlayın. Kullanıcı birini seçer, bilgisayar 1/3 ihtimalle taş, makas ya da kağıttan birini seçer. Program iki seçimi karşılaştırıp kazananı söyler.

Kullanıcı girdisi şunlardan biri olmalıdır:

* Taş
* Makas
* Kağıt

Girdi bunlardan biri değilse program tekrar girmesini ister.

Python'ın **random** kütüphanesindeki **randint()** fonksiyonunu kullanın.

**Örnek Çalıştırma**
```
(Taş, Kağıt, Makas): elma
Geçersiz seçim, tekrar deneyin.
(Taş, Kağıt, Makas): Kağıt
bilgisayar: taş, siz: kağıt - kazandınız
```

> 💡 Seçenekleri bir listeye koyup indeksleriyle çalışın. Her elemanın kendinden sonrakini yendiği bir sıra (`kağıt, taş, makas`) kazananı bulmayı kolaylaştırır.

Çözüm: [`problem1_tas_makas_kagit.py`](problem1_tas_makas_kagit.py)

---

## Problem 2 - 1'den N'e Kadar Toplam

Program bir **N** sayısını girdi olarak alır ve 1'den N'e kadar (N dahil) olan sayıların toplamını hesaplar. **Formül kullanmadan** yapın.

**Örnek Çalıştırma**
```
N sayısını girin: 10
1'den 10'e kadar toplam: 55
```

> 💡 `range(1, n + 1)` ile 1'den n'e kadar sayıları dolaşabilirsiniz.

Çözüm: [`problem2_toplam.py`](problem2_toplam.py)

---

## Problem 3 - Faktöriyel

Program bir **N** sayısını girdi olarak alır ve N!'i hesaplar.

**Örnek Çalıştırma**
```
N sayısını girin: 5
5! = 120
```

> 💡 0! = 1 olduğuna dikkat edin.

Çözüm: [`problem3_faktoriyel.py`](problem3_faktoriyel.py)

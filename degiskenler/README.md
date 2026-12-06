# Değişkenler

**Konular:** değişken, `input()`, `int()` / `str()` dönüşümü, string birleştirme ve dilimleme.

Aşağıdaki örneklerde kullanıcının girdiği değerler **kalın** yazılmıştır.

---

## Problem 1 - Yaş Bulma

Program kullanıcıya doğum yılını sorar ve 2019 itibariyle yaşını söyler.

**Örnek Çalıştırma 1**
```
Doğum Tarihinizi Giriniz: 1971
2019 itibariyle 48 yaşındasınız
```

**Örnek Çalıştırma 2**
```
Doğum Tarihinizi Giriniz: 1990
2019 itibariyle 29 yaşındasınız
```

> 💡 `input()` her zaman metin (`str`) döndürür. Çıkarma yapabilmek için önce `int()` ile sayıya çevirin.

Çözüm: [`problem1_yas_bulma.py`](problem1_yas_bulma.py)

---

## Problem 2 - Kelime Çarpımı

Program bir kelime ve bir sayı alır, kelimeyi o sayı kadar arka arkaya yazar.

**Örnek Çalıştırma 1**
```
Bir kelime giriniz: Mars
Kelimenin kaç kere tekrar edeceğini giriniz: 3
MarsMarsMars
```

**Örnek Çalıştırma 2**
```
Bir kelime giriniz: 12. Cadde
Kelimenin kaç kere tekrar edeceğini giriniz: 2
12. Cadde12. Cadde
```

> 💡 Python'da `"ab" * 3` ifadesi `"ababab"` verir.

Çözüm: [`problem2_kelime_carpimi.py`](problem2_kelime_carpimi.py)

---

## Problem 3 - Şifre Üretici

Program bir kelime ve doğum yılı alır. Kelimenin sonuna doğum yılının son 2 hanesini ekleyerek şifre üretir.

**Örnek Çalıştırma 1**
```
Bir kelime giriniz: erzurum
Doğum tarihinizi giriniz: 1980
Şifreniz erzurum80 olarak belirlendi.
```

**Örnek Çalıştırma 2**
```
Bir kelime giriniz: araba
Doğum tarihinizi giriniz: 1973
Şifreniz araba73 olarak belirlendi.
```

> 💡 Bir metnin son iki karakterini `metin[-2:]` ile alabilirsiniz.

Çözüm: [`problem3_sifre_uretici.py`](problem3_sifre_uretici.py)

# Stringler

**Konular:** string metotları (`lower()`, `isupper()` ...), karakterler üzerinde dolaşma.

## Problem 1 - Küçük Harf Kontrolü

Girilen bir kelimenin tamamen küçük harflerden oluşup oluşmadığını yazan bir program yazın.

* `ahmet`, `erzurum`, `ankara` gibi girdiler için ekrana "girilen kelimeler küçük harflerden oluşur"
* `Ahmet`, `erzURum`, `ANKARA` gibi girdiler için ekrana "kelimede büyük harfler vardır"

yazmalıdır.

**Örnek Çalıştırma 1**
```
Bir kelime girin: erzurum
girilen kelimeler küçük harflerden oluşur
```

**Örnek Çalıştırma 2**
```
Bir kelime girin: erzURum
kelimede büyük harfler vardır
```

> 💡 Bir harfin büyük olup olmadığını `harf.isupper()` ile kontrol edebilirsiniz. `any()` ve `for` ile birleştirmeyi deneyin.

Çözüm: [`problem1_kucuk_harf.py`](problem1_kucuk_harf.py)

"""Problem 1 - Girilen kelimenin tamamen küçük harflerden oluşup oluşmadığını
söyler."""


def buyuk_harf_var_mi(kelime):
    """Kelimede en az bir büyük harf varsa True döner."""
    return any(harf.isupper() for harf in kelime)


kelime = input("Bir kelime girin: ")

if buyuk_harf_var_mi(kelime):
    print("kelimede büyük harfler vardır")
else:
    print("girilen kelimeler küçük harflerden oluşur")

print("ÖĞRENCİ NOT DEĞERLENDİRME PROGRAMI")
print("-" * 40)

ogrenci_sayisi = int(input("Kaç öğrenci var?: "))

notlar = []
toplam = 0
gecen = 0
kalan = 0

for i in range(1, ogrenci_sayisi + 1):
    notu = int(input(f"{i} öğrenci notunu giriniz: "))

    if notu < 0 or notu > 100:
        print("Hatalı not! 0-100 arası giriniz.")
        continue

    notlar.append(notu)
    toplam += notu

    if notu >= 50:
        print("Durum: Geçti ✅")
        gecen += 1
    else:
        print("Durum: Kaldı ❌")
        kalan += 1

    print("-" * 20)


ortalama = toplam / len(notlar)

print("\n SINIF SONUÇLARI")
print("Sınıf Ortalaması:", ortalama)
print("Geçen Öğrenci Sayısı:", gecen)
print("Kalan Öğrenci Sayısı:", kalan)

if ortalama >= 85:
    print("Sınıf Başarısı: Çok İyi ⭐⭐⭐")
elif ortalama >= 70:
    print("Sınıf Başarısı: İyi ⭐⭐")
elif ortalama >= 50:
    print("Sınıf Başarısı: Orta ⭐")
else:
    print("Sınıf Başarısı: Zayıf ❗")


en_yuksek = max(notlar)
en_dusuk = min(notlar)

print("\nEn Yüksek Not:", en_yuksek)
print("En Düşük Not:", en_dusuk)
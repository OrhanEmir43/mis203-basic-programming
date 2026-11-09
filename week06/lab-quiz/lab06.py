branslar = ("Yazılım", "Tasarım", "Pazarlama")
tum_ogrenciler = []
ogrenci1 = ["Orhan".strip(), [branslar[0]]]
ogrenci2 = ["Emir".strip(), [branslar[1]]]
ogrenci3 = ["MehmetHan".strip(), [branslar[2]]]

tum_ogrenciler.append(ogrenci1)
tum_ogrenciler.append(ogrenci2)
tum_ogrenciler.append(ogrenci3)

baskan = ["Başkan Kadir".strip(), [branslar[0]]]
tum_ogrenciler.insert(0, baskan)

ogrenci_sayisi = len(tum_ogrenciler)
print(f"Toplam kayıtlı öğrenci sayısı: {ogrenci_sayisi}")

tum_ogrenciler.remove(ogrenci3)

cikan_ogrenci = tum_ogrenciler.pop()
print(f"Sistemden en son çıkan öğrenci: {cikan_ogrenci[0]}")

tum_ogrenciler.append(["Burak Tan".strip(), ["Tasarım"]])
alfabetik = sorted(tum_ogrenciler)
print(alfabetik)
print(tum_ogrenciler)
tum_ogrenciler.sort()
print(tum_ogrenciler)

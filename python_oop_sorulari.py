# Soru 1: Öğrenci sınıfı örneği
class Ogrenci:
    def __init__(self, ad, no, notlar=None):
        self.ad = ad
        self.no = no
        self.notlar = notlar if notlar else []

    def not_ekle(self, yeni_not):
        if 0 <= yeni_not <= 100:
            self.notlar.append(yeni_not)
        else:
            print("Hata: Not 0-100 aralığında olmalı!")

    def ortalama_hesapla(self):
        if len(self.notlar) == 0:
            return 0
        return sum(self.notlar) / len(self.notlar)

    def bilgileri_goster(self):
        ort = self.ortalama_hesapla()
        print(f"Öğrenci: {self.ad} ({self.no}), Notlar: {self.notlar}, Ortalama: {ort:.2f}")



ogr1 = Ogrenci("Ali", "12345", [85, 90, 78])
ogr1.bilgileri_goster()

# Soru 2: Hesap Makinesi örneği
class HesapMakinesi:
    def topla(self, a, b):
        return a + b

    def cikar(self, a, b):
        return a - b

    def carp(self, a, b):
        return a * b

    def bol(self, a, b):
        if b == 0:
            return "Hata: Sıfıra bölme mümkün değil!"
        return a / b


# Örnek kullanım
h = HesapMakinesi()
print(h.topla(10, 5))
print(h.bol(10, 0))

# Soru 3: kitap örneği
class Kitap:
    def __init__(self, baslik, yazar, sayfa_sayisi):
        if sayfa_sayisi < 0:
            raise ValueError("Sayfa sayısı negatif olamaz!")
        self.baslik = baslik
        self.yazar = yazar
        self.sayfa_sayisi = sayfa_sayisi
        self.okunan = 0

    def oku(self, sayfa):
        if self.okunan + sayfa > self.sayfa_sayisi:
            print("Tüm kitap okundu.")
            self.okunan = self.sayfa_sayisi
        else:
            self.okunan += sayfa

    def bilgi_goster(self):
        print(f"{self.baslik} by {self.yazar} - {self.sayfa_sayisi} sayfa, {self.okunan} sayfa okundu")


# Örnek
k = Kitap("Python", "Ali", 300)
k.bilgi_goster()

# Soru 4: Banka Hesabı Sınıfı
class BankaHesabi:
    def __init__(self, hesap_no, sahip, bakiye=0):
        self.hesap_no = hesap_no
        self.sahip = sahip
        self.bakiye = bakiye
        self.islemler = []

    def para_yatir(self, miktar):
        self.bakiye += miktar
        self.islemler.append(f"+{miktar} TL")

    def para_cek(self, miktar):
        if miktar > self.bakiye:
            print("Yetersiz bakiye!")
        else:
            self.bakiye -= miktar
            self.islemler.append(f"-{miktar} TL")

    def durum(self):
        print(f"Bakiye: {self.bakiye} TL, Son işlem: {self.islemler[-1] if self.islemler else 'Yok'}")


# Örnek
h = BankaHesabi("12345", "Ahmet", 1000)
h.para_yatir(500)
h.para_cek(300)
h.durum()

import math

# Soru 4: geometrik şekil
class Sekil:
    def alan(self):
        pass

    def cevre(self):
        pass

class Dikdortgen(Sekil):
    def __init__(self, genislik, yukseklik):
        if genislik < 0 or yukseklik < 0:
            raise ValueError("Negatif değer olamaz!")
        self.genislik = genislik
        self.yukseklik = yukseklik

    def alan(self):
        return self.genislik * self.yukseklik

    def cevre(self):
        return 2 * (self.genislik + self.yukseklik)


class Daire(Sekil):
    def __init__(self, yaricap):
        if yaricap < 0:
            raise ValueError("Negatif değer olamaz!")
        self.yaricap = yaricap

    def alan(self):
        return math.pi * self.yaricap ** 2

    def cevre(self):
        return 2 * math.pi * self.yaricap


# Örnek
d = Dikdortgen(5, 3)
print(f"Alan: {d.alan()}, Çevre: {d.cevre()}")

c = Daire(4)
print(f"Alan: {c.alan():.2f}, Çevre: {c.cevre():.2f}")

#Çalışan Yönetim Sistemi
class Calisan:
    def __init__(self, ad, maas, departman):
        self.ad = ad
        self.maas = maas
        self.departman = departman

    def bilgi(self):
        return f"{self.ad} - {self.departman} Departmanı, Maaş: {self.maas} TL"


class Yonetici(Calisan):
    def __init__(self, ad, maas, departman, ekip_buyuklugu):
        super().__init__(ad, maas, departman)
        self.ekip_buyuklugu = ekip_buyuklugu

    def bilgi(self):
        yeni_maas = self.maas + self.ekip_buyuklugu * 100
        return f"{self.ad} - {self.departman} Departmanı, Yönetici, Ekip: {self.ekip_buyuklugu} kişi, Maaş: {yeni_maas} TL"


class Muhendis(Calisan):
    def __init__(self, ad, maas, departman, proje_sayisi):
        super().__init__(ad, maas, departman)
        self.proje_sayisi = proje_sayisi

    def bilgi(self):
        yeni_maas = self.maas + self.proje_sayisi * 200
        return f"{self.ad} - {self.departman}, Mühendis, Proje: {self.proje_sayisi}, Maaş: {yeni_maas} TL"


# Örnekler
n = Calisan("Ali", 5000, "IT")
print(n.bilgi())

y = Yonetici("Mehmet", 8000, "IT", 5)
print(y.bilgi())

m = Muhendis("Ayşe", 7000, "AR-GE", 3)
print(m.bilgi())

#Kütüphane Yönetim Sistemi
class Kitap:
    def __init__(self, ad, yazar):
        self.ad = ad
        self.yazar = yazar
        self.odunc_alindi = False

class Uye:
    def __init__(self, ad):
        self.ad = ad
        self.kitaplar = []

    def kitap_al(self, kitap):
        if len(self.kitaplar) >= 3:
            print("Bir üye en fazla 3 kitap alabilir!")
        elif kitap.odunc_alindi:
            print("Kitap zaten başka bir üyede!")
        else:
            kitap.odunc_alindi = True
            self.kitaplar.append(kitap)
            print(f"{kitap.ad} kitabı {self.ad}'e verildi.")

    def kitap_iade(self, kitap):
        if kitap in self.kitaplar:
            kitap.odunc_alindi = False
            self.kitaplar.remove(kitap)
            print(f"{kitap.ad} kitabı iade edildi.")


# Örnek kullanım
k1 = Kitap("Python", "Ali")
k2 = Kitap("C++", "Veli")
uye1 = Uye("Ahmet")

uye1.kitap_al(k1)
uye1.kitap_al(k2)

#Ev Otomasyon Sistemi
class Cihaz:
    def __init__(self, ad):
        self.ad = ad
        self.acik = False

    def ac(self):
        self.acik = True

    def kapa(self):
        self.acik = False

    def durum(self):
        return "Açık" if self.acik else "Kapalı"


class Isik(Cihaz):
    def __init__(self, konum, acik=False):
        super().__init__("Işık")
        self.konum = konum
        self.acik = acik

    def __str__(self):
        return f"{self.konum} ışığı {'açık' if self.acik else 'kapalı'}"


class Termostat(Cihaz):
    def __init__(self, konum, sicaklik=22):
        super().__init__("Termostat")
        self.konum = konum
        self.sicaklik = sicaklik

    def __str__(self):
        return f"{self.konum} ısısı {self.sicaklik}°C"


class GuvenlikKamerasi(Cihaz):
    def __init__(self, konum, aktif=False):
        super().__init__("Kamera")
        self.konum = konum
        self.acik = aktif

    def __str__(self):
        return f"{self.konum} kamerası {'aktif' if self.acik else 'kapalı'}"


# Örnek kullanım
i = Isik("Salon", True)
t = Termostat("Oturma", 22)
g = GuvenlikKamerasi("Giriş", True)
print(i)
print(t)
print(g)

9. E-ticaret Sepet Sistemi
class Urun:
    def __init__(self, ad, fiyat, stok):
        self.ad = ad
        self.fiyat = fiyat
        self.stok = stok


class Sepet:
    def __init__(self):
        self.urunler = {}

    def urun_ekle(self, urun, adet):
        if adet > urun.stok:
            print("Stok yetersiz!")
        else:
            self.urunler[urun.ad] = (urun, adet)

    def toplam(self):
        return sum(urun.fiyat * adet for urun, adet in self.urunler.values())

    def indirim_uygula(self, oran):
        toplam = self.toplam()
        indirim = toplam * (oran / 100)
        return toplam - indirim


# Örnek
u1 = Urun("Laptop", 5000, 10)
sepet = Sepet()
sepet.urun_ekle(u1, 2)
print(f"Sepet Toplamı: {sepet.toplam()} TL, İndirimli: {sepet.indirim_uygula(10)} TL")

# Veri Analiz Aracı
import csv
import statistics

class VeriAnaliz:
    def __init__(self, dosya_yolu):
        self.dosya_yolu = dosya_yolu
        self.veriler = []

    def yukle(self):
        try:
            with open(self.dosya_yolu, "r") as f:
                okuyucu = csv.reader(f)
                next(okuyucu)
                for satir in okuyucu:
                    try:
                        self.veriler.append(float(satir[0]))
                    except:
                        continue
        except FileNotFoundError:
            print("Dosya bulunamadı!")

    def analiz_et(self):
        if not self.veriler:
            print("Veri yok!")
            return
        print(f"Ortalama: {statistics.mean(self.veriler):.2f}")
        print(f"Medyan: {statistics.median(self.veriler):.2f}")
        print(f"Standart Sapma: {statistics.stdev(self.veriler):.2f}")


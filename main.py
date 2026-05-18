from services.musteri_servisi import MusteriServisi
from services.paket_servisi import PaketServisi
from services.fatura_servisi import FaturaServisi
from services.talep_servisi import TalepServisi
from models.paket import KonusmaPaketi
from utils.formatlama import para_formatla, tarih_formatla
from utils.dogrulama import pozitif_sayi_dogrula, bos_olmayani_dogrula, boolean_dogrula
from datetime import datetime

#util fonksiyonları test

print(f"Para formatlama: {para_formatla(1000)}")
print(f"Tarih formatlama: {tarih_formatla('2022-01-01')}")
print(f"Pozitif sayı doğrulama: {pozitif_sayi_dogrula(100)}")
print(f"Bos olmayani dogrulama: {bos_olmayani_dogrula('test')}")
print(f"Boolean dogrulama: {boolean_dogrula(True)}")  


musteri_servisi = MusteriServisi()
paket_servisi = PaketServisi()
fatura_servisi = FaturaServisi()
talep_servisi = TalepServisi()

musteri_listesi = musteri_servisi.tum_musteriler()
musteri = musteri_servisi.musteri_kayit("Ahmet", "Yilmaz", "12345678901", "5555555555")
print(musteri)

musteri.bakiye_yukle(200)
print(f"Bakiye: {para_formatla(musteri.get_bakiye())}")

paket = KonusmaPaketi("Konusma500", 100, 30, 500)
paket_servisi.paket_ata(musteri, paket)
print(f"Aktif paket: {musteri.get_aktif_paket()}")

fatura = fatura_servisi.fatura_olustur(musteri, 50, datetime.now())
print(fatura)

talep = talep_servisi.talep_olustur(musteri, "Internet yavas", "sikayet", "Hiz sorunu")
print(talep)
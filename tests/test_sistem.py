"""Sistem testleri"""
import pytest
from datetime import datetime
from services.musteri_servisi import MusteriServisi
from services.paket_servisi import PaketServisi
from services.fatura_servisi import FaturaServisi
from services.talep_servisi import TalepServisi
from models.paket import KonusmaPaketi

def test_sistem_fatura_akisi():
    #fatura akışını test eder
    musteri_servisi = MusteriServisi()
    paket_servisi = PaketServisi()
    fatura_servisi = FaturaServisi()
    talep_servisi = TalepServisi()
    
    musteri = musteri_servisi.musteri_kayit("Ahmet", "Yilmaz", "12345678901", "5551234567")
    musteri.bakiye_yukle(500)
    
    paket = KonusmaPaketi("Konusma500", 100, 30, 500)
    paket_servisi.paket_ata(musteri, paket)
    assert musteri.get_aktif_paket().get_paket_adi() == "Konusma500"
    
    tarih = datetime.now()
    fatura = fatura_servisi.fatura_olustur(musteri, 200, tarih)
    fatura_servisi.odeme_yap(fatura.get_fatura_no())
    assert fatura.get_odendi_mi() == True  

def test_sistem_talep_akisi():
    #talep akışını test eder
    musteri_servisi = MusteriServisi()
    talep_servisi = TalepServisi()
    
    musteri = musteri_servisi.musteri_kayit("Ahmet", "Yilmaz", "12345678901", "5551234567")
    talep = talep_servisi.talep_olustur(musteri, "Internet yavas", "sikayet", "Hiz sorunu")
    assert talep.get_durum() == "acik"
    talep_servisi.talep_kapat(talep.get_talep_no())
    assert talep.get_durum() == "kapali"  




def test_sistem_entegrasyon():
    #sistem entegrasyonunu test eder
    musteri_servisi = MusteriServisi()
    paket_servisi = PaketServisi()
    fatura_servisi = FaturaServisi()
    talep_servisi = TalepServisi()
    
    musteri = musteri_servisi.musteri_kayit("Ahmet", "Yilmaz", "12345678901", "5551234567")
    musteri.bakiye_yukle(500)
    tarih = datetime.now()
    
    paket = KonusmaPaketi("Konusma500", 100, 30, 500)
    paket_servisi.paket_ata(musteri, paket)
    assert musteri.get_aktif_paket().get_paket_adi() == "Konusma500"

    fatura = fatura_servisi.fatura_olustur(musteri, 200, tarih)
    fatura_servisi.odeme_yap(fatura.get_fatura_no())
    assert fatura.get_odendi_mi() == True

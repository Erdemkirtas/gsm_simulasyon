import pytest
from datetime import datetime
from services.musteri_servisi import MusteriServisi
from services.paket_servisi import PaketServisi
from services.fatura_servisi import FaturaServisi
from services.talep_servisi import TalepServisi
from models.paket import KonusmaPaketi

def test_musteri_kayit_ve_bakiye():
    musteri_servisi=MusteriServisi()
    musteri=musteri_servisi.musteri_kayit("Ahmet", "Yilmaz", "12345678901", "5551234567")
    assert musteri.get_telefon_no()=="5551234567"
    assert musteri.get_tc_no()=="12345678901"
    musteri.bakiye_yukle(200)
    assert musteri.get_bakiye() == 200

def test_musteri_ve_paket_ata():
    musteri_serivisi=MusteriServisi()
    musteri=musteri_serivisi.musteri_kayit("Ahmet", "Yilmaz", "12345678901", "5551234567")
    paket_serivisi=PaketServisi()
    paket=KonusmaPaketi("Konusma500", 100, 30, 500)
    musteri.bakiye_yukle(200)
    paket_serivisi.paket_ata(musteri, paket)
    assert musteri.get_aktif_paket().get_paket_adi() == "Konusma500"    

def test_musteri_ve_fatura_olustur():
    musteri_servisi = MusteriServisi()
    musteri = musteri_servisi.musteri_kayit("Ahmet", "Yilmaz", "12345678901", "5551234567")
    fatura_servisi = FaturaServisi()
    tarih = datetime.now()
    fatura = fatura_servisi.fatura_olustur(musteri, 200, tarih)
    assert fatura.get_tutar() == 200
    assert fatura.get_tarih() == tarih

def test_musteri_paket_fatura_islemleri():
    musteri_servisi = MusteriServisi()
    paket_servisi = PaketServisi()
    fatura_servisi = FaturaServisi()
    
    musteri = musteri_servisi.musteri_kayit("Ahmet", "Yilmaz", "12345678901", "5551234567")
    musteri.bakiye_yukle(500)
    
    paket = KonusmaPaketi("Konusma500", 100, 30, 500)
    paket_servisi.paket_ata(musteri, paket)
    assert musteri.get_aktif_paket().get_paket_adi() == "Konusma500"
    
    tarih = datetime.now()
    fatura = fatura_servisi.fatura_olustur(musteri, 200, tarih)
    fatura_servisi.odeme_yap(fatura.get_fatura_no())
    assert fatura.get_odendi_mi() == True

def test_musteri_paket_talep():
    musteri_servisi = MusteriServisi()
    paket_servisi = PaketServisi()
    talep_servisi = TalepServisi()
    
    musteri = musteri_servisi.musteri_kayit("Ahmet", "Yilmaz", "12345678901", "5551234567")
    musteri.bakiye_yukle(500)
    
    paket = KonusmaPaketi("Konusma500", 100, 30, 500)
    paket_servisi.paket_ata(musteri, paket)
    assert musteri.get_aktif_paket().get_paket_adi() == "Konusma500"

    talep = talep_servisi.talep_olustur(musteri, "Internet yavas", "sikayet", "Hiz sorunu")
    assert talep.get_durum() == "acik"
    talep_servisi.talep_kapat(talep.get_talep_no())
    assert talep.get_durum() == "kapali"


    

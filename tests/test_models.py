# model testleri
import pytest
from datetime import datetime
from models.kullanici import Kullanici
from models.musteri import Musteri
from models.paket import KonusmaPaketi
from models.fatura import Fatura

def test_kullanici_olusturma():
    # Kullanıcı oluşturma işlemini test eder.
    kullanici = Kullanici("Ahmet", "Yilmaz", "12345678901", "5551234567")
    assert kullanici.get_ad() == "Ahmet"

def test_gecersiz_tc_no():
    # tc no uzunluğunun 11 olmasını test eder.
    with pytest.raises(ValueError):
        Kullanici("Ahmet", "Yilmaz", "1234567890", "5551234567")

def test_bos_soyad():
    #soyadın boş olmamasını test ederç
    with pytest.raises(ValueError):
        Kullanici("Ahmet", "", "12345678901", "5551234567")

def test_musteri_olusturma():
    #müşteri oluşturma işlemini dener
    musteri=Musteri("Ahmet", "Yilmaz", "12345678901", "5551234567", "1")
    assert musteri.get_ad() == "Ahmet"
    assert musteri.get_bakiye() == 0
    assert musteri.get_aktif_paket() is None
    assert musteri.get_talepler() == [] 
    
def test_musteri_bakiye_ekle():
    #bakiye yükleme işlemini test eder
    musteri=Musteri("Ahmet", "Yilmaz", "12345678901", "5551234567", "1")
    musteri.bakiye_yukle(100)
    assert musteri.get_bakiye() == 100  

def test_musteri_negatif_bakiye():
    #negtif bakiye girilemez
    musteri=Musteri("Ahmet", "Yilmaz", "12345678901", "5551234567", "1")
    with pytest.raises(ValueError):
        musteri.bakiye_yukle(-100)  

def test_paket_olusturma():
    #paket oluşturma
    paket=KonusmaPaketi("Konusma500", 100, 30, 500)
    assert paket.get_paket_adi() == "Konusma500"
    assert paket.get_fiyat() == 100
    assert paket.get_sure() == 30
    assert paket.get_dakika() == 500  

def test_paket_negatif_fiyat():
    #fiyat negatif olamaz
    with pytest.raises(ValueError):
        KonusmaPaketi("Konusma500", -100, 30, 500)  

def test_fatura_olusturma():
    #fatura oluşturma
    musteri = Musteri("Ahmet", "Yilmaz", "12345678901", "5551234567", "M1")
    tarih = datetime.now()
    fatura = Fatura("000001", musteri, 100, tarih)
    assert fatura.get_tutar() == 100
    assert fatura.get_odendi_mi() == False

def test_fatura_odeme_yap():
    #fatura ödeme
    musteri = Musteri("Ahmet", "Yilmaz", "12345678901", "5551234567", "M1")
    musteri.bakiye_yukle(100)
    tarih = datetime.now()
    fatura = Fatura("000001", musteri, 100, tarih)
    assert fatura.get_odendi_mi() == False
    fatura.odeme_yap()
    assert fatura.get_odendi_mi() == True   
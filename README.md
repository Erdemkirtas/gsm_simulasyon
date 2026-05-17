# GSM Operatörü Simülasyonu

Bu proje YZM202 dersi kapsamında geliştirilmiş bir GSM operatörü simülasyonudur.

## Özellikler
- Müşteri kayıt ve yönetimi
- Paket atama (Konuşma, İnternet, SMS)
- Fatura oluşturma ve ödeme
- Talep yönetimi (Şikayet, Arıza, Paket Değişiklik)

## Kurulum
1. Python 3.12 veya üzeri yükleyin
2. Projeyi klonlayın: git clone https://github.com/Erdemkirtas/gsm_simulasyon.git
3. Proje dizinine girin: cd gsm_simulasyon
4. Pytest kurun: pip install pytest

## Kullanılan Teknolojiler
- Python 3.12
- pytest (test framework)

## Geliştirici
- Erdem Kırtaş
## Çalıştırma

python main.py

## Testler

pytest tests/ -v

## Proje Yapısı

gsm_simulasyon/
├── main.py
├── models/
│   ├── kullanici.py
│   ├── musteri.py
│   ├── paket.py
│   ├── talep.py
│   └── fatura.py
├── services/
│   ├── musteri_servisi.py
│   ├── paket_servisi.py
│   ├── fatura_servisi.py
│   └── talep_servisi.py
├── utils/
│   ├── dogrulama.py
│   └── formatlama.py
└── tests/
    ├── test_models.py
    ├── test_entegrasyon.py
    └── test_sistem.py
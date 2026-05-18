#formatlama fonksiyonları
def para_formatla(tutar):
    return f"{tutar:,.2f} TL"   

def tarih_formatla(tarih):
    if isinstance(tarih, str):
        return tarih
    return tarih.strftime("%d.%m.%Y")
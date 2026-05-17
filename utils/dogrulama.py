def tc_no_sorgulama(tc_no):
    if len(tc_no)!=11:
        raise ValueError("TC no 11 haneli olmalıdır")
    for rakam in tc_no:
        if not rakam.isdigit():
            raise ValueError("TC no rakamlardan oluşmalıdır")
    return True 


def telefon_no_sorgulama(telefon_no):
    if len(telefon_no)!=10:
        raise ValueError("telefon rakamı 10 haheni olmalı")
    for rakam in telefon_no:
        if not rakam.isdigit():
            raise ValueError("telefon rakamı rakamlardan oluşmalıdır")
    return True 


def pozitif_sayi_dogrula(sayi):
    if not isinstance(sayi,(int,float)) or sayi <=0:
        raise ValueError("Sayı pozitif olmalıdır.")
    return True 

def bos_olmayani_dogrula(metin):
    if not metin or not metin.strip():
        raise ValueError("Metin boş olamaz")
    return True

def boolean_dogrula(deger):
    if not isinstance(deger, bool):
        raise ValueError("Değer boolean olmalıdır")
    return True 
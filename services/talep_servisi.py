from models.talep import SikayetTalebi, ArizaTalebi, PaketDegisiklikTalebi
class TalepServisi:
    """
    Bu servis, taleplerin oluşturulması, sorgulanması ve ödenmesi işlemlerini yönetir.
    """
    def __init__(self):
        self.__talepler=[]
        self.__sayac=1

    def talep_olustur(self,musteri,aciklama,talep_turu,ekstra=None):
        # Talep numarasını oluşturur.
        talep_no = str(self.__sayac).zfill(6)
        if talep_turu=="sikayet":
            talep=SikayetTalebi(talep_no,musteri,aciklama,ekstra)
        elif talep_turu=="ariza":
            talep=ArizaTalebi(talep_no,musteri,aciklama,ekstra)
        elif talep_turu=="paket_degisiklik":
            talep=PaketDegisiklikTalebi(talep_no,musteri,aciklama,ekstra)
        else:
            raise ValueError("Geçersiz talep türü")
        self.__talepler.append(talep)
        self.__sayac+=1
        return talep
    
    def talep_sorgula(self,talep_no):
        # Talep numarasını kullanarak faturayı sorgular.
        for talep in self.__talepler:
            if talep.get_talep_no()==talep_no:
                return talep
        return None

    def talep_kapat(self,talep_no):
        # Talep numarasını kullanarak faturayı sorgular.
        talep=self.talep_sorgula(talep_no)
        if talep is None:
            raise ValueError("talep bulunamadı")
        talep.set_durum("kapali")
        return "talep başarıyla kapatıldı."
        
    

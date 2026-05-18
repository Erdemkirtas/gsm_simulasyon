from models.fatura import Fatura
"""
Bu servis, faturaların oluşturulması, sorgulanması ve ödenmesi işlemlerini yönetir.
"""
class FaturaServisi:
    def __init__(self):
        self.__faturalar=[]
        self.__sayac=1

    def fatura_olustur(self, musteri, tutar, tarih):
        # Fatura numarasını oluşturur.
        fatura_no = str(self.__sayac).zfill(6)
        fatura = Fatura(fatura_no, musteri, tutar, tarih)
        self.__faturalar.append(fatura)
        self.__sayac += 1
        return fatura

    def fatura_sorgula(self,fatura_no):
        # Fatura numarasını kullanarak faturayı sorgular.
        for fatura in self.__faturalar:
            if fatura.get_fatura_no()==fatura_no:
                return fatura
        return None

    def odeme_yap(self,fatura_no):
        # Fatura numarasını kullanarak ödeme yapar.
        fatura=self.fatura_sorgula(fatura_no)
        if not fatura:
            raise ValueError("fatura bulunamadı")
        musteri=fatura.get_musteri()
        if musteri.get_bakiye()<fatura.get_tutar():
            raise ValueError("yetersiz bakiye")
        musteri.set_bakiye(musteri.get_bakiye()-fatura.get_tutar())
        fatura.odeme_yap()
        return "ödeme başarıyla yapıldı."

        
    
    

    
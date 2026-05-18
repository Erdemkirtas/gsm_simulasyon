from models.musteri import Musteri
"""
Bu servis, müşteri bilgilerini yönetir.
"""
class MusteriServisi:
    def __init__(self):
        self.__musteriler=[]
        self.__sayac=1

    def musteri_kayit(self,ad,soyad,tc_no,telefon_no):
        #Müşteri numarasını oluşturur.
        musteri_no=f"M{self.__sayac}"
        musteri=Musteri(ad,soyad,tc_no,telefon_no,musteri_no)
        self.__musteriler.append(musteri)
        self.__sayac+=1
        return musteri  
    
    def musteri_sorgulama(self,telefon_no):
        #Müşteri numarasını kullanarak müşteriyi sorgular.
        for musteri in self.__musteriler:
            if musteri.get_telefon_no()==telefon_no:
                return musteri
        return None

    def tum_musteriler(self):
        return self.__musteriler


        
    
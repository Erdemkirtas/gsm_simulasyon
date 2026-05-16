class Paket:
    def __init__(self,paket_adi,fiyat,sure):
        self.set_paket_adi(paket_adi)
        self.set_fiyat(fiyat)
        self.set_sure(sure)

    def get_paket_adi(self):
        return self.__paket_adi

    def get_fiyat(self):
        return self.__fiyat

    def get_sure(self):
        return self.__sure

    def set_paket_adi(self,paket_adi):
        if not paket_adi or not paket_adi.strip():
            raise ValueError("Paket adı boş olamaz")
        self.__paket_adi = paket_adi

    def set_fiyat(self, fiyat):
        if not isinstance(fiyat, (int, float)) or fiyat < 0:
           raise ValueError("Fiyat negatif değer alamaz.")
        self.__fiyat = fiyat

    def set_sure(self,sure):
        if not isinstance(sure,(int,float)) or sure<0:
            raise ValueError("Süre negatif değer alamaz.")
        self.__sure=sure

    def __str__(self):
        return f"Paket adı: {self.__paket_adi}, Fiyat: {self.__fiyat}, Süre: {self.__sure}"
    
            


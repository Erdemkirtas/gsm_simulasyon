from models.kullanici import Kullanici

class Musteri(Kullanici):
    def __init__(self, ad, soyad, tc_no, telefon_no, musteri_no):
        super().__init__(ad, soyad, tc_no, telefon_no)
        self.__musteri_no = musteri_no
        self.__bakiye = 0
        self.__aktif_paket = None
        self.__talepler = []

    def __str__(self):
        return f"Ad: {self.get_ad()}, Soyad: {self.get_soyad()}, TC No: {self.get_tc_no()}, Telefon No: {self.get_telefon_no()},Müşteri No: {self.__musteri_no}, Bakiye: {self.__bakiye}"

    def set_bakiye(self,bakiye):
        if not isinstance(bakiye, (int, float)) or bakiye < 0:
            raise ValueError("Bakiye negatif değer alamaz")
        self.__bakiye = bakiye

    def get_bakiye(self):
        return self.__bakiye
    
    def get_musteri_no(self):
        return self.__musteri_no
    
    def get_aktif_paket(self):
        return self.__aktif_paket
    
    def get_talepler(self):
        return self.__talepler
    
    def set_aktif_paket(self,paket):
        self.__aktif_paket = paket
    
    def set_talepler(self,talepler):
        self.__talepler = talepler
    
    def bakiye_yukle(self,tutar):
        if tutar <0:
            raise ValueError("Tutar negatif değer olamaz.")
        self.__bakiye += tutar


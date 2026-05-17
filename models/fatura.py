class Fatura:
    """
    Fatura sınıfının yapıcı (constructor) metodu.
    Yeni bir fatura nesnesi oluşturulurken gerekli atamaları ve kontrolleri yapar.
     """
    def __init__(self,fatura_no,musteri,tutar,tarih,odendi_mi=False):
        self.set_fatura_no(fatura_no)
        self.set_musteri(musteri)
        self.set_tutar(tutar)
        self.set_tarih(tarih)
        self.set_odendi_mi(odendi_mi)

        # --- GETTER METODLARI (Kapsüllenmiş verilere erişim sağlar) ---

    def get_fatura_no(self):
        return self.__fatura_no
    
    def get_musteri(self):
        return self.__musteri
    
    def get_tutar(self):
        return self.__tutar
    
    def get_tarih(self):
        return self.__tarih
    
    def get_odendi_mi(self):
        return self.__odendi_mi
        # --- SETTER METODLARI (Verileri doğrular ve güvenli bir şekilde atar) ---
    
    def set_fatura_no(self,fatura_no):
        if not fatura_no or not fatura_no.isdigit() or len(fatura_no) != 6:
            raise ValueError("Fatura numarası 6 haneli rakam olmalıdır")
        self.__fatura_no = fatura_no
    
    def set_musteri(self,musteri):
        # Müşteri bilgisinin boş bırakılmasını engeller.
        if not musteri:
            raise ValueError("Müşteri boş olamaz")
        self.__musteri = musteri
    
    def set_tutar(self,tutar):
        # Tutar kontrolü yapılır.   
        if not isinstance(tutar,(int,float)) or tutar < 0:
            raise ValueError("Tutar negatif değer alamaz")
        self.__tutar = tutar
    
    def set_tarih(self,tarih):
        # Tarih bilgisinin boş bırakılmasını engeller.
        if not tarih:
            raise ValueError("Tarih boş olamaz")
        self.__tarih = tarih
    
    def set_odendi_mi(self,odendi_mi):
        # Odendi mi kontrolü yapılır.       
        if not isinstance(odendi_mi,bool):
            raise ValueError("Odendi mi boolean değer olmalıdır")
        self.__odendi_mi = odendi_mi
    
    
    # --- İŞLEVSEL METODLAR ---
    def odeme_yap(self):
        self.__odendi_mi = True
        return "Ödeme başarıyla yapıldı."
    
    def __str__(self):
        return f"Fatura no: {self.__fatura_no}, Musteri: {self.__musteri.get_telefon_no()}, Tutar: {self.__tutar}, Tarih: {self.__tarih}, Odendi mi: {self.__odendi_mi}"
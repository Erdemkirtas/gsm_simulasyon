class Talep:
    """
    Talep sınıfı, temel talep bilgilerini (no, müşteri, açıklama, durum) içerir.
    Diğer talep sınıfları (SikayetTalebi, ArizaTalebi, PaketDegisiklikTalebi) bu sınıftan miras alır.
    """
    def __init__(self,talep_no,musteri,aciklama,durum="acik"):
        #setter metotlar
        self.set_talep_no(talep_no)
        self.set_musteri(musteri)
        self.set_aciklama(aciklama)
        self.set_durum(durum)

    def get_talep_no(self):
        return self.__talep_no

    def get_musteri(self):
        return self.__musteri

    def get_aciklama(self):
        return self.__aciklama
    
    def get_durum(self):
        return self.__durum
    
    def set_talep_no(self,talep_no):
        # Talep numarasının 6 haneli rakamlardan oluşmasını kontrol eder.
        if not talep_no or not talep_no.isdigit() or len(talep_no) != 6:
            raise ValueError("Talep numarası 6 haneli rakam olmalıdır")
        self.__talep_no = talep_no

    def set_musteri(self,musteri):
        # Müşteri bilgisinin boş bırakılmasını engeller.
        if not musteri:
            raise ValueError("Müşteri boş olamaz")
        self.__musteri = musteri

    def set_aciklama(self,aciklama):
        # Açıklama bilgisinin boş veya sadece boşluktan oluşmasını engeller.
        if not aciklama or not aciklama.strip():
            raise ValueError("Açıklama boş olamaz")
        self.__aciklama = aciklama
    
    def set_durum(self,durum):
        # Durumun belirtilen değerlerden biri olup olmadığını kontrol eder.
        if durum not in ["acik", "isleniyor", "kapali"]:
           raise ValueError("Durum geçersiz")
        self.__durum = durum

    
    def __str__(self):
        
        return f"Talep no: {self.__talep_no}, Musteri: {self.__musteri.get_telefon_no()}, Aciklama: {self.__aciklama}, Durum: {self.__durum}"


class SikayetTalebi(Talep):
    #SikayetTalebi sınıfı, Talep sınıfından miras alır.
    #SikayetTalebi sınıfına özel ek özellikler (sikayet_konusu) içerir.
    def __init__(self,talep_no,musteri,aciklama,sikayet_konusu):
        super().__init__(talep_no,musteri,aciklama)
        self.__sikayet_konusu=sikayet_konusu

    def get_sikayet_konusu(self):
        return self.__sikayet_konusu
    
    def set_sikayet_konusu(self,sikayet_konusu):
        # Sikayet konusunun boş veya sadece boşluktan oluşmasını engeller.
        if not sikayet_konusu or not sikayet_konusu.strip():
            raise ValueError("Sikayet konusu boş olamaz")
        self.__sikayet_konusu = sikayet_konusu

    def __str__(self):
        return f"Talep no: {self.get_talep_no()}, Musteri: {self.get_musteri().get_telefon_no()}, Aciklama: {self.get_aciklama()}, Durum: {self.get_durum()}, Sikayet Konusu: {self.get_sikayet_konusu()}"


class ArizaTalebi(Talep):
    #ArizaTalebi sınıfı, Talep sınıfından miras alır.
    #ArizaTalebi sınıfına özel ek özellikler (ariza_konusu) içerir.
    def __init__(self,talep_no,musteri,aciklama,ariza_konusu):
        super().__init__(talep_no,musteri,aciklama)
        self.__ariza_konusu=ariza_konusu

    def get_ariza_konusu(self):
        return self.__ariza_konusu
    
    def set_ariza_konusu(self,ariza_konusu):
        # Ariza konusunun boş veya sadece boşluktan oluşmasını engeller.
        if not ariza_konusu or not ariza_konusu.strip():
            raise ValueError("Ariza konusu boş olamaz")
        self.__ariza_konusu = ariza_konusu

    def __str__(self):
        return f"Talep no: {self.get_talep_no()}, Musteri: {self.get_musteri().get_telefon_no()}, Aciklama: {self.get_aciklama()}, Durum: {self.get_durum()}, Ariza Konusu: {self.get_ariza_konusu()}"
    

class PaketDegisiklikTalebi(Talep):
    #PaketDegisiklikTalebi sınıfı, Talep sınıfından miras alır.
    #PaketDegisiklikTalebi sınıfına özel ek özellikler (paket) içerir.
    def __init__(self,talep_no,musteri,aciklama,paket):
        #setter metotlar
        super().__init__(talep_no,musteri,aciklama)
        self.__paket=paket

    def get_paket(self):
        return self.__paket
    
    def set_paket(self,paket):
        if not paket:
            raise ValueError("Paket boş olamaz")
        self.__paket = paket

    def __str__(self):
        # str metodu, talebin bilgilerini formatlı bir şekilde döndürür.
        return f"Talep no: {self.get_talep_no()}, Musteri: {self.get_musteri().get_telefon_no()}, Aciklama: {self.get_aciklama()}, Durum: {self.get_durum()}, Paket: {self.get_paket().get_paket_adi()}"

    
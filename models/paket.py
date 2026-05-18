class Paket:
    """
    Paket sınıfı, temel paket özelliklerini (isim, fiyat, süre) içerir.
    Diğer paket sınıfları (Konuşma, İnternet, SMS) bu sınıftan miras alır.
    """
    
    def __init__(self,paket_adi,fiyat,sure):
        #setter metotlar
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
        # Paket adının boş veya sadece boşluktan oluşmasını engeller.
        if not paket_adi or not paket_adi.strip():
            raise ValueError("Paket adı boş olamaz")
        self.__paket_adi = paket_adi

    def set_fiyat(self, fiyat):
        # Fiyatın pozitif bir sayı (int veya float) olmasını kontrol eder.
        if not isinstance(fiyat, (int, float)) or fiyat < 0:
           raise ValueError("Fiyat negatif değer alamaz.")
        self.__fiyat = fiyat

    def set_sure(self,sure):
        # Sürenin pozitif bir sayı (int veya float) olmasını kontrol eder.
        if not isinstance(sure,(int,float)) or sure<0:
            raise ValueError("Süre negatif değer alamaz.")
        self.__sure=sure

    def __str__(self):
        return f"Paket adı: {self.__paket_adi}, Fiyat: {self.__fiyat}, Süre: {self.__sure}"


class KonusmaPaketi(Paket):
    """
    KonuşmaPaketi sınıfı, Paket sınıfından miras alır.
    Konuşma paketlerine özel ek özellikler (dakika) içerir.
    """
    
    def __init__(self,paket_adi,fiyat,sure,dakika):
        super().__init__(paket_adi,fiyat,sure)
        self.__dakika=dakika

    def get_dakika(self):
        return self.__dakika

    def __str__(self):
        return f"Paket adı: {self.get_paket_adi()}, Fiyat: {self.get_fiyat()}, Süre: {self.get_sure()}, Dakika: {self.get_dakika()}"

    
class InternetPaketi(Paket):
    #InternetPaketi sınıfı, Paket sınıfından miras alır.
    #Internet paketlerine özel ek özellikler (GB) içerir.
    def __init__(self,paket_adi,fiyat,sure,gb):
        super().__init__(paket_adi,fiyat,sure)
        self.__gb=gb
    
    def get_gb(self):
        return self.__gb

    def __str__(self):
        return f"Paket adı: {self.get_paket_adi()}, Fiyat: {self.get_fiyat()}, Süre: {self.get_sure()}, GB: {self.get_gb()}"


class SmsPaketi(Paket):
    #SmsPaketi sınıfı, Paket sınıfından miras alır.
    #Sms paketlerine özel ek özellikler (sms_sayisi) içerir.
    def __init__(self,paket_adi,fiyat,sure,sms_sayisi):
        super().__init__(paket_adi,fiyat,sure)
        self.__sms_sayisi=sms_sayisi

    def get_sms_sayisi(self):
        return self.__sms_sayisi
    
    def __str__(self):
        # str metodu, paketin bilgilerini formatlı bir şekilde döndürür.
        return f"Paket adı: {self.get_paket_adi()}, Fiyat: {self.get_fiyat()}, Süre: {self.get_sure()}, SMS Sayısı: {self.get_sms_sayisi()}"
    
            


class Kullanici:
    def __init__(self, ad, soyad, tc_no, telefon_no):
        self.set_ad(ad)
        self.set_soyad(soyad)
        self.set_tc_no(tc_no)
        self.set_telefon_no(telefon_no)
    
    
    def get_ad(self):
        return self.__ad

    def get_soyad(self):
        return self.__soyad
    
    def get_tc_no(self):
        return self.__tc_no

    def get_telefon_no(self):
        return self.__telefon_no

    
    def set_ad(self, ad):
        if not ad or not ad.strip():
            raise ValueError("Ad boş olamaz")
        self.__ad = ad  

    def set_soyad(self, soyad):
        if not soyad or not soyad.strip():
            raise ValueError("Soyad boş olamaz")
        self.__soyad = soyad
    
    def set_tc_no(self, tc_no):
        if not tc_no or not tc_no.isdigit() or len(tc_no) != 11:
            raise ValueError("TC Kimlik No 11 haneli rakam olmalıdır")
        self.__tc_no = tc_no
        
    def set_telefon_no(self, telefon_no):
        if not telefon_no or not telefon_no.isdigit():
            raise ValueError("Telefon Numarası sadece rakamlardan oluşmalıdır")
        self.__telefon_no = telefon_no

    def __str__(self):
        
        return f"Ad: {self.__ad}, Soyad: {self.__soyad}, TC No: {self.__tc_no}, Telefon No: {self.__telefon_no}"




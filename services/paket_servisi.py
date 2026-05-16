from models.paket import KonusmaPaketi, InternetPaketi, SmsPaketi
class PaketServisi:
    def __init__(self):
        self.__paketler=[]

    def paket_ata(self, musteri, paket):
        if musteri.get_bakiye() < paket.get_fiyat():
            raise ValueError("Yetersiz bakiye") 
        musteri.set_aktif_paket(paket)
        musteri.set_bakiye(musteri.get_bakiye() - paket.get_fiyat())
        return "Paket başarıyla atandı."

    def paket_degistir(self, musteri, yeni_paket):
        if musteri.get_aktif_paket() is None:
            raise ValueError("Mevcut paket bulunamadı")
        self.paket_ata(musteri, yeni_paket)

    def paketleri_listele(self):
        return self.__paketler
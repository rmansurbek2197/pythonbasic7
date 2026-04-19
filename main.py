class SozUzunligi:
    def __init__(self, matn):
        self.matn = matn

    def sozni_ayir(self):
        self.sozlari = self.matn.split()

    def eng_uzun_soz(self):
        self.eng_uzun_soz = max(self.sozlari, key=len)
        return self.eng_uzun_soz

    def eng_qisqa_soz(self):
        self.eng_qisqa_soz = min(self.sozlari, key=len)
        return self.eng_qisqa_soz

    def soz_uzunligi(self):
        self.eng_uzun_soz_uzunligi = len(self.eng_uzun_soz)
        self.eng_qisqa_soz_uzunligi = len(self.eng_qisqa_soz)
        return self.eng_uzun_soz_uzunligi, self.eng_qisqa_soz_uzunligi


def asosiy_funktsiya():
    matn = "Men yaxshi kurashaman va sport bilan shug'ullanaman, chunki sport mening sevimli mashg'ulotim."
    su = SozUzunligi(matn)
    su.sozni_ayir()
    eng_uzun_soz = su.eng_uzun_soz()
    eng_qisqa_soz = su.eng_qisqa_soz()
    eng_uzun_soz_uzunligi, eng_qisqa_soz_uzunligi = su.soz_uzunligi()
    print("Matndagi eng uzun so'z:", eng_uzun_soz)
    print("Matndagi eng uzun so'zning uzunligi:", eng_uzun_soz_uzunligi)
    print("Matndagi eng qisqa so'z:", eng_qisqa_soz)
    print("Matndagi eng qisqa so'zning uzunligi:", eng_qisqa_soz_uzunligi)


asosiy_funktsiya()
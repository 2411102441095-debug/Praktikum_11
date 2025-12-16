from i_validator import IValidator

class SksValidator(IValidator):
    def validate(self, mahasiswa) -> bool:
        print("Menjalankan validasi SKS...")
        return mahasiswa["sks"] >= 144

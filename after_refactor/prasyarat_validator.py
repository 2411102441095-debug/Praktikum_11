from i_validator import IValidator

class PrasyaratValidator(IValidator):
    def validate(self, mahasiswa) -> bool:
        print("Menjalankan validasi Prasyarat...")
        return mahasiswa["punya_prasyarat"] == True

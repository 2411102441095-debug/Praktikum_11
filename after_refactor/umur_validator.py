from i_validator import IValidator

class UmurValidator(IValidator):
    def validate(self, mahasiswa) -> bool:
        print("Menjalankan validasi Umur...")
        return mahasiswa["umur"] >= 18

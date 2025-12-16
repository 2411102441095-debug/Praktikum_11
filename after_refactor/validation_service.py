from i_validator import IValidator

class ValidationService:
    def __init__(self, validator: IValidator):
        self.validator = validator

    def run_validation(self, mahasiswa):
        print(f"Memulai validasi untuk {mahasiswa['nama']}...")
        hasil = self.validator.validate(mahasiswa)

        if hasil:
            print("Validasi berhasil!")
        else:
            print("Validasi gagal!")

        return hasil

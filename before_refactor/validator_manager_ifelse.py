print("===== BAGIAN 1 — KODE BURUK (Before Refactor) =====\n")

class ValidatorManager:
    def validate(self, mahasiswa):
        print(f"Memulai validasi untuk {mahasiswa['nama']}...")

        if mahasiswa["tipe_validasi"] == "sks":
            if mahasiswa["sks"] >= 144:
                print("Validasi SKS lulus.")
                return True
            else:
                print("Validasi SKS gagal.")
                return False

        elif mahasiswa["tipe_validasi"] == "prasyarat":
            if mahasiswa["punya_prasyarat"]:
                print("Validasi prasyarat lulus.")
                return True
            else:
                print("Validasi prasyarat gagal.")
                return False

        else:
            print("Tipe validasi tidak dikenal.")
            return False


# Contoh Test
mhs1 = {"nama": "Andi", "sks": 150, "punya_prasyarat": True, "tipe_validasi": "sks"}
mhs2 = {"nama": "Budi", "sks": 120, "punya_prasyarat": False, "tipe_validasi": "prasyarat"}

print("--- Test Kode Buruk 1 (Validasi SKS) ---")
ValidatorManager().validate(mhs1)

print("\n--- Test Kode Buruk 2 (Validasi Prasyarat) ---")
ValidatorManager().validate(mhs2)

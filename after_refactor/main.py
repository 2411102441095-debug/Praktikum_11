from validator_factory import ValidationFactory
from validation_service import ValidationService

mhsA = {"nama": "Andi", "sks": 150, "punya_prasyarat": True, "umur": 20}
mhsB = {"nama": "Budi", "sks": 120, "punya_prasyarat": False, "umur": 17}

print("===== BAGIAN 2 — KODE REFACTOR (SRP + OCP + DIP) =====\n")

print("\n=== Skenario 1: Validasi SKS ===")
v1 = ValidationFactory.create("sks")
ValidationService(v1).run_validation(mhsA)

print("\n=== Skenario 2: Validasi Prasyarat ===")
v2 = ValidationFactory.create("prasyarat")
ValidationService(v2).run_validation(mhsB)

print("\n=== Skenario 3: Validasi Umur (Bukti OCP) ===")
v3 = ValidationFactory.create("umur")
ValidationService(v3).run_validation(mhsA)

print("\n===== SELESAI =====")

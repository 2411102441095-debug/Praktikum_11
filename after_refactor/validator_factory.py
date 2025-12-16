from sks_validator import SksValidator
from prasyarat_validator import PrasyaratValidator
from umur_validator import UmurValidator

class ValidationFactory:
    @staticmethod
    def create(tipe: str):
        tipe = tipe.lower()

        if tipe == "sks":
            return SksValidator()
        elif tipe == "prasyarat":
            return PrasyaratValidator()
        elif tipe == "umur":
            return UmurValidator()

        raise ValueError("Tipe validator tidak dikenal")

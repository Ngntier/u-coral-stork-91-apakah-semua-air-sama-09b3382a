# Air keran yang kursus branding: isinya sama, harganya yang beda kelas.
from pathlib import Path
import os

jawaban = "Tidak — air botol itu air keran yang kursus branding, pulang-pulang harganya naik seribu kali lipat."
# Isinya sama persis; yang berubah cuma kemasan dan keberanian memasang harga.

def main():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(jawaban, encoding="utf-8")

if __name__ == "__main__":
    main()

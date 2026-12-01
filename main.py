# Horoskop satu baris: ramalan deploy yang berbelok ke bug lama penulisnya sendiri.
import os

# Desain: satu kalimat, dua babak — babak 1 ramalan positif (deploy Jumat
# mulus menurut bintang), babak 2 belokan (reviewer menemukan bug lama
# penulisnya sendiri). Komedinya dari kontras: ramalan gagal total, dan
# pelakunya adalah diri sendiri dari tahun lalu.
TEXT = "Bintang-bintang meramal deploy Jumatmu mulus, sampai reviewer menemukan bug itu ditulis olehmu sendiri tahun lalu."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()

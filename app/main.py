import random

def main():
    while True:
        print("=" * 94)
        head = "Guess The Number"
        print(head.center(94))
        print("=" * 94)

        angka_rahasia = random.randint(1, 100)
        
        try:
            kesempatan = int(input("Masukkan Kesempatan Yang anda inginkan : "))
        except ValueError:
            print("Masukkan angka jumlah kesempatan yang valid!")
            continue

        menang = False
        while kesempatan > 0:
            try:
                tebakan = int(input(f"\nTebak angka (1-100) | Sisa {kesempatan}: "))
            except ValueError:
                print("Masukkan angka yang valid!")
                continue

            kesempatan -= 1

            if tebakan == angka_rahasia:
                print("Selamat anda benar menjawabnya!")
                menang = True
                break
            elif tebakan < angka_rahasia:
                print("Terlalu Kecil!")
            else:
                print("Terlalu Besar!")

        if not menang:
            print("-" * 94)
            print(f"Kesempatan anda habis! Angka rahasianya adalah {angka_rahasia}")

        # --- Bagian Loop Pilihan Lanjut atau Selesai ---
        print("-" * 94)
        print("1. Mau lanjut")
        print("2. Selesai")
        
        pilihan = input("Pilih menu (1/2): ")
        
        if pilihan == '2':
            print("Terima kasih sudah bermain!")
            break
        elif pilihan == '1':
            print("\nMemulai game baru...\n")
            continue
        else:
            print("Pilihan tidak valid, keluar dari program.")
            break

if __name__ == "__main__":
    main()
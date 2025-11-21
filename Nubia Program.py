def hitung_umur(tgl_lahir, bln_lahir, thn_lahir, tgl_sekarang, bln_sekarang, thn_sekarang):
    
    tahun = thn_sekarang - thn_lahir
    bulan = bln_sekarang - bln_lahir
    hari = tgl_sekarang - tgl_lahir

    if hari < 0:
        bulan -= 1
        hari += 30  

    if bulan < 0:
        tahun -= 1
        bulan += 12

    return tahun, bulan, hari


def main():
    print("=== Aplikasi Penghitung Umur Nubia ===")

    while True:
        print("\nMasukkan tanggal lahirmu:")
        tgl_lahir = int(input("Tanggal (1-31): "))
        bln_lahir = int(input("Bulan (1-12): "))
        thn_lahir = int(input("Tahun: "))

        print("\nMasukkan tanggal hari ini:")
        tgl_sekarang = int(input("Tanggal (1-31): "))
        bln_sekarang = int(input("Bulan (1-12): "))
        thn_sekarang = int(input("Tahun: "))

        umur_tahun, umur_bulan, umur_hari = hitung_umur(
            tgl_lahir, bln_lahir, thn_lahir,
            tgl_sekarang, bln_sekarang, thn_sekarang
        )

        print("\n=== Hasil Perhitungan Umur ===")
        print(f"Usiamu Adalah : {umur_tahun} tahun, {umur_bulan} bulan, {umur_hari} hari\n")

        # Tanya ulang
        ulang = input("Apakah Mau Hitung lagi? (Iya/Tidak): ").lower()
        if ulang != "Iya":
            print("Matur Nuwun Sampun Damel aplikasi Nubia")
            break


if __name__ == "__main__":
    main()

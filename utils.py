
def input_data():

    data = {}

    # Input Cuaca
    while True:
        cuaca = input("Masukkan Cuaca (cerah/mendung/hujan): ").lower()

        if cuaca in ["cerah", "mendung", "hujan"]:
            data["cuaca"] = cuaca
            break
        else:
            print("Input tidak valid!")

    # Input Suhu
    while True:
        try:
            suhu = float(input("Masukkan Suhu Udara (°C): "))

            if 0 <= suhu <= 50:
                data["suhu"] = suhu
                break
            else:
                print("Suhu harus antara 0 - 50°C")

        except ValueError:
            print("Masukkan angka!")

    # Input Slump
    while True:
        try:
            slump = float(input("Masukkan Nilai Slump Test (cm): "))

            if 0 <= slump <= 30:
                data["slump"] = slump
                break
            else:
                print("Slump harus antara 0 - 30 cm")

        except ValueError:
            print("Masukkan angka!")

    # Input Jam
    while True:
        try:
            jam = int(input("Masukkan Jam Pengecoran (0-23): "))

            if 0 <= jam <= 23:
                data["jam"] = jam
                break
            else:
                print("Jam harus antara 0 - 23")

        except ValueError:
            print("Masukkan angka!")

    # Input Bekisting
    while True:
        bekisting = input("Bekisting Siap? (ya/tidak): ").lower()

        if bekisting in ["ya", "tidak"]:
            data["bekisting"] = bekisting
            break
        else:
            print("Input tidak valid!")

    # Input Tulangan
    while True:
        tulangan = input("Tulangan Lolos Inspeksi? (ya/tidak): ").lower()

        if tulangan in ["ya", "tidak"]:
            data["tulangan"] = tulangan
            break
        else:
            print("Input tidak valid!")

    return data
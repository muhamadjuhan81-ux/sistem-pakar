RULES = [

# ======================
# R1
# ======================
{
    "id": "R1",
    "decision": "Tunda Pengecoran",
    "reason": "Cuaca hujan dapat menurunkan mutu beton.",
    "condition": lambda d:
        d["cuaca"] == "hujan"
},

# ======================
# R2
# ======================
{
    "id": "R2",
    "decision": "Tunda Pengecoran",
    "reason": "Bekisting belum siap sehingga tidak mampu menahan beban beton segar.",
    "condition": lambda d:
        d["bekisting"] == "tidak"
},

# ======================
# R3
# ======================
{
    "id": "R3",
    "decision": "Tunda Pengecoran",
    "reason": "Tulangan belum lolos inspeksi sehingga belum memenuhi persyaratan teknis.",
    "condition": lambda d:
        d["tulangan"] == "tidak"
},

# ======================
# R4
# ======================
{
    "id": "R4",
    "decision": "Tunda Pengecoran",
    "reason": "Nilai slump test kurang dari 7 cm sehingga beton memiliki workability yang rendah.",
    "condition": lambda d:
        d["slump"] < 7
},

# ======================
# R5
# ======================
{
    "id": "R5",
    "decision": "Tunda Pengecoran",
    "reason": "Nilai slump test lebih dari 12 cm terlalu encer dan berpotensi mengalami segregasi.",
    "condition": lambda d:
        d["slump"] > 12
},

# ======================
# R6
# ======================
{
    "id": "R6",
    "decision": "Tunda Pengecoran",
    "reason": "Suhu udara terlalu tinggi sehingga dapat mempercepat penguapan air dan menurunkan kualitas beton.",
    "condition": lambda d:
        d["suhu"] > 35
},

# ======================
# R7
# ======================
{
    "id": "R7",
    "decision": "Lakukan Pengecoran",
    "reason": "Seluruh kondisi pengecoran pada pagi hari telah memenuhi persyaratan teknis.",
    "condition": lambda d:
        d["cuaca"] == "cerah"
        and 20 <= d["suhu"] <= 35
        and 7 <= d["slump"] <= 12
        and 6 <= d["jam"] <= 11
        and d["bekisting"] == "ya"
        and d["tulangan"] == "ya"
},

# ======================
# R8
# ======================
{
    "id": "R8",
    "decision": "Lakukan Pengecoran",
    "reason": "Kondisi pengecoran pada waktu tersebut masih memenuhi persyaratan pelaksanaan.",
    "condition": lambda d:
        d["cuaca"] == "cerah"
        and 20 <= d["suhu"] <= 30
        and 7 <= d["slump"] <= 12
        and 15 <= d["jam"] <= 22
        and d["bekisting"] == "ya"
        and d["tulangan"] == "ya"
},

# ======================
# R9
# ======================
{
    "id": "R9",
    "decision": "Lakukan Pengecoran",
    "reason": "Cuaca mendung tanpa hujan masih layak untuk pengecoran.",
    "condition": lambda d:
        d["cuaca"] == "mendung"
        and 20 <= d["suhu"] <= 35
        and 7 <= d["slump"] <= 12
        and d["bekisting"] == "ya"
        and d["tulangan"] == "ya"
},

# ======================
# R10
# ======================
{
    "id": "R10",
    "decision": "Tunda Pengecoran",
    "reason": "Pengecoran pada siang hari dengan suhu di atas 35°C tidak direkomendasikan karena dapat mempercepat penguapan air pada beton dan berpotensi menurunkan kualitas beton.",
    "condition": lambda d:
        11 <= d["jam"] <= 15
        and d["suhu"] > 35
},

# ======================
# R11
# ======================
{
    "id": "R11",
    "decision": "Tunda Pengecoran",
    "reason": "Beton memiliki workability yang rendah sehingga sulit dipadatkan..",
    "condition": lambda d:
        d["cuaca"] == "cerah"
        and d["slump"] < 7
},

# ======================
# R12
# ======================
{
    "id": "R12",
    "decision": "Tunda Pengecoran",
    "reason": "Beton terlalu encer sehingga berpotensi mengalami segregasi.",
    "condition": lambda d:
        d["cuaca"] == "cerah"
        and d["slump"] > 12
},

# ======================
# R13
# ======================
{
    "id": "R13",
    "decision": "Tunda Pengecoran",
    "reason": "Bekisting belum siap meskipun kondisi cuaca mendukung.",
    "condition": lambda d:
        d["cuaca"] == "mendung"
        and d["bekisting"] == "tidak"
},

# ======================
# R14
# ======================
{
    "id": "R14",
    "decision": "Tunda Pengecoran",
    "reason": "Tulangan belum lolos inspeksi sehingga belum memenuhi persyaratan pekerjaan..",
    "condition": lambda d:
        d["cuaca"] == "cerah"
        and d["tulangan"] == "tidak"
},

# ======================
# R15
# ======================
{
    "id": "R15",
    "decision": "Tunda Pengecoran",
    "reason": "Suhu terlalu tinggi meskipun cuaca mendung.",
    "condition": lambda d:
        d["cuaca"] == "mendung"
        and d["suhu"] > 35
},

# ======================
# R16
# ======================
{
    "id": "R16",
    "decision": "Tunda Pengecoran",
    "reason": "Pengecoran sebelum pukul 06.00 tidak direkomendasikan.",
    "condition": lambda d:
        d["jam"] < 6
},

# ======================
# R17
# ======================
{
    "id": "R17",
    "decision": "Tunda Pengecoran",
    "reason": "Pengecoran setelah pukul 22.00 tidak direkomendasikan karena keterbatasan pencahayaan pengawasan, dan kondisi fisik pekerja diprioritaskan.",
    "condition": lambda d:
        d["jam"] > 22
},

# ======================
# R18
# ======================
{
    "id": "R18",
    "decision": "Lakukan Pengecoran",
    "reason": "Kondisi cuaca, suhu, dan waktu berada pada kondisi yang direkomendasikan untuk pengecoran.",
    "condition": lambda d:
        d["cuaca"] == "cerah"
        and 20 <= d["suhu"] <= 35
        and 6 <= d["jam"] <= 11
},

# ======================
# R19
# ======================
{
    "id": "R19",
    "decision": "Lakukan Pengecoran",
    "reason": "Nilai slump test, bekisting, dan tulangan telah memenuhi persyaratan teknis.",
    "condition": lambda d:
        7 <= d["slump"] <= 12
        and d["bekisting"] == "ya"
        and d["tulangan"] == "ya"
},

# ======================
# R20
# ======================
{
    "id": "R20",
    "decision": "Lakukan Pengecoran",
    "reason": "Seluruh parameter telah memenuhi persyaratan teknis pengecoran beton.",
    "condition": lambda d:
        d["cuaca"] != "hujan"
        and 20 <= d["suhu"] <= 35
        and 7 <= d["slump"] <= 12
        and 6 <= d["jam"] <= 22
        and d["bekisting"] == "ya"
        and d["tulangan"] == "ya"
},

# ======================
# R21
# ======================
{
    "id": "R21",
    "decision": "Tunda Pengecoran",
    "reason": "Suhu di bawah 20°C tidak direkomendasikan karena dapat memperlambat proses hidrasi beton.",
    "condition": lambda d:
        d["suhu"] < 20
},

# ======================
# R22 (Default Rule)
# ======================
{
    "id": "R22",
    "decision": "Tunda Pengecoran",
    "reason": "Data yang dimasukkan tidak sesuai dengan aturan pada basis pengetahuan.",
    "condition": lambda d: False
}

]
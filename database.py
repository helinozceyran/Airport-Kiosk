
import sqlite3


baglanti = sqlite3.connect("flights.db")


imlec = baglanti.cursor()


imlec.execute("""
CREATE TABLE IF NOT EXISTS ucuslar (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ucus_no TEXT NOT NULL,
    hava_yolu TEXT NOT NULL,
    nereden TEXT NOT NULL,
    nereye TEXT NOT NULL,
    tarih TEXT NOT NULL,
    saat TEXT NOT NULL,
    fiyat REAL NOT NULL,
    bos_koltuk INTEGER NOT NULL
)
""")


ucuslar = [
    ("TK101", "THY", "Ankara", "İstanbul", "2027-01-10", "09:00", 1800, 45),
    ("PC202", "Pegasus", "Ankara", "İzmir", "2027-01-10", "11:30", 1250, 32),
    ("VF303", "AnadoluJet", "İstanbul", "Antalya", "2027-01-11", "14:00", 1450, 28),
    ("TK404", "THY", "İzmir", "Ankara", "2027-01-12", "16:30", 1650, 40),
    ("PC505", "Pegasus", "İstanbul", "Ankara", "2027-01-12", "18:00", 1100, 20)
]

imlec.executemany("""
INSERT INTO ucuslar
(ucus_no, hava_yolu, nereden, nereye, tarih, saat, fiyat, bos_koltuk)
VALUES (?, ?, ?, ?, ?, ?, ?, ?)
""", ucuslar)


baglanti.commit()


baglanti.close()

print("Veri tabanı başarıyla oluşturuldu!")


import sqlite3

baglanti = sqlite3.connect("flights.db")
imlec = baglanti.cursor()

imlec.execute("SELECT * FROM ucuslar")

ucuslar = imlec.fetchall()

for ucus in ucuslar:
    print(ucus)

baglanti.close()

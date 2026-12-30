
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import sqlite3
from datetime import datetime
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from xml.sax.saxutils import escape


pencere = tk.Tk()
pencere.title("Havalimanı Bilet Satış Sistemi")
pencere.geometry("1000x650")
pencere.configure(bg="#101D35")


# PDF oluşturma fonksiyonu
def bilet_pdf_olustur(secilen_ucus, yolcu):
    dosya_yolu = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("PDF Dosyası", "*.pdf")],
        initialfile="ucak_bileti.pdf"
    )

    if not dosya_yolu:
        return False

    try:
        # Türkçe karakter desteği için Arial fontu
        pdfmetrics.registerFont(
            TTFont("Arial", "C:/Windows/Fonts/arial.ttf")
        )

        stiller = getSampleStyleSheet()

        baslik = ParagraphStyle(
            "Baslik",
            parent=stiller["Title"],
            fontName="Arial",
            fontSize=22,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#101D35"),
            spaceAfter=20
        )

        normal = ParagraphStyle(
            "Normal",
            parent=stiller["Normal"],
            fontName="Arial",
            fontSize=11,
            leading=18
        )

        belge = SimpleDocTemplate(
            dosya_yolu,
            pagesize=A4
        )

        icerik = []

        icerik.append(
            Paragraph("UÇAK BİLETİ", baslik)
        )

        icerik.append(
            Paragraph(
                "HAVALİMANI BİLET SATIŞ KİOSKU",
                ParagraphStyle(
                    "AltBaslik",
                    parent=normal,
                    alignment=TA_CENTER
                )
            )
        )

        icerik.append(Spacer(1, 25))

        ucus_verileri = [
            ["Uçuş Bilgisi", "Detay"],
            ["Hava Yolu", escape(str(secilen_ucus["hava_yolu"]))],
            ["Uçuş Numarası", escape(str(secilen_ucus["ucus_no"]))],
            ["Kalkış", escape(str(secilen_ucus["nereden"]))],
            ["Varış", escape(str(secilen_ucus["nereye"]))],
            ["Tarih", escape(str(secilen_ucus["tarih"]))],
            ["Saat", escape(str(secilen_ucus["saat"]))],
            ["Bilet Ücreti", str(secilen_ucus["fiyat"]) + " TL"]
        ]

        yolcu_verileri = [
            ["Yolcu Bilgisi", "Detay"],
            ["Ad", escape(yolcu["ad"])],
            ["Soyad", escape(yolcu["soyad"])],
            ["Doğum Tarihi", escape(yolcu["dogum_tarihi"])]
        ]

        tablo1 = Table(ucus_verileri, colWidths=[150, 300])
        tablo2 = Table(yolcu_verileri, colWidths=[150, 300])

        tablo_stili = TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2878D0")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, -1), "Arial"),
            ("FONTSIZE", (0, 0), (-1, -1), 10),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 10),
            ("BACKGROUND", (0, 1), (-1, -1), colors.whitesmoke)
        ])

        tablo1.setStyle(tablo_stili)
        tablo2.setStyle(tablo_stili)

        icerik.append(
            Paragraph("UÇUŞ BİLGİLERİ", normal)
        )
        icerik.append(Spacer(1, 10))
        icerik.append(tablo1)

        icerik.append(Spacer(1, 30))

        icerik.append(
            Paragraph("YOLCU BİLGİLERİ", normal)
        )
        icerik.append(Spacer(1, 10))
        icerik.append(tablo2)

        icerik.append(Spacer(1, 40))

        icerik.append(
            Paragraph(
                "Bu belge eğitim amaçlı oluşturulmuş bir bilet simülasyonudur.",
                normal
            )
        )

        belge.build(icerik)

        return True

    except Exception as hata:
        messagebox.showerror(
            "PDF Hatası",
            "PDF oluşturulamadı:\n" + str(hata)
        )
        return False


def ucuslari_getir(hava_yolu="Tümü"):
    baglanti = sqlite3.connect("flights.db")
    imlec = baglanti.cursor()

    if hava_yolu == "Tümü":
        imlec.execute("SELECT * FROM ucuslar")
    else:
        imlec.execute(
            "SELECT * FROM ucuslar WHERE hava_yolu = ?",
            (hava_yolu,)
        )

    ucuslar = imlec.fetchall()
    baglanti.close()

    return ucuslar


def ana_ekran():
    for widget in pencere.winfo_children():
        widget.destroy()

    pencere.configure(bg="#101D35")

    tk.Label(
        pencere,
        text="HAVALİMANI",
        font=("Arial", 18, "bold"),
        fg="white",
        bg="#101D35"
    ).pack(pady=(100, 10))

    tk.Label(
        pencere,
        text="Bilet Satış Kiosku",
        font=("Arial", 30, "bold"),
        fg="white",
        bg="#101D35"
    ).pack(pady=10)

    tk.Label(
        pencere,
        text="Uçuşunuzu seçerek biletinizi kolayca satın alabilirsiniz.",
        font=("Arial", 13),
        fg="#C5D0E0",
        bg="#101D35"
    ).pack(pady=25)

    tk.Button(
        pencere,
        text="BİLET SATIN AL",
        font=("Arial", 16, "bold"),
        bg="#2878D0",
        fg="white",
        width=22,
        height=2,
        cursor="hand2",
        command=ucus_ekrani
    ).pack(pady=35)


def ucus_ekrani():
    for widget in pencere.winfo_children():
        widget.destroy()

    pencere.configure(bg="#101D35")

    tk.Label(
        pencere,
        text="UÇUŞ SEÇİMİ",
        font=("Arial", 25, "bold"),
        fg="white",
        bg="#101D35"
    ).pack(pady=20)

    tk.Label(
        pencere,
        text="Hava yolu tercihi:",
        font=("Arial", 12),
        fg="white",
        bg="#101D35"
    ).pack()

    hava_yolu_secimi = ttk.Combobox(
        pencere,
        values=["Tümü", "THY", "Pegasus", "AnadoluJet"],
        state="readonly",
        font=("Arial", 11),
        width=25
    )

    hava_yolu_secimi.pack(pady=10)
    hava_yolu_secimi.set("Tümü")

    tablo = ttk.Treeview(
        pencere,
        columns=("No", "Hava Yolu", "Nereden", "Nereye",
                 "Tarih", "Saat", "Fiyat"),
        show="headings"
    )

    for sutun in (
        "No", "Hava Yolu", "Nereden", "Nereye",
        "Tarih", "Saat", "Fiyat"
    ):
        tablo.heading(sutun, text=sutun)
        tablo.column(sutun, width=110)

    tablo.pack(fill="both", expand=True, padx=20, pady=15)

    def tabloyu_guncelle():
        for satir in tablo.get_children():
            tablo.delete(satir)

        ucuslar = ucuslari_getir(hava_yolu_secimi.get())

        for ucus in ucuslar:
            tablo.insert("", "end", values=ucus[1:8])

    hava_yolu_secimi.bind(
        "<<ComboboxSelected>>",
        lambda event: tabloyu_guncelle()
    )

    tabloyu_guncelle()

    def ucus_sec():
        secim = tablo.selection()

        if not secim:
            messagebox.showwarning(
                "Uyarı",
                "Lütfen bir uçuş seçin."
            )
            return

        ucus = tablo.item(secim[0], "values")

        secilen_ucus = {
            "ucus_no": ucus[0],
            "hava_yolu": ucus[1],
            "nereden": ucus[2],
            "nereye": ucus[3],
            "tarih": ucus[4],
            "saat": ucus[5],
            "fiyat": ucus[6]
        }

        yolcu_ekrani(secilen_ucus)

    tk.Button(
        pencere,
        text="UÇUŞU SEÇ",
        font=("Arial", 12, "bold"),
        command=ucus_sec
    ).pack(pady=10)

    tk.Button(
        pencere,
        text="GERİ DÖN",
        font=("Arial", 10),
        command=ana_ekran
    ).pack(pady=5)


def yolcu_ekrani(secilen_ucus):
    for widget in pencere.winfo_children():
        widget.destroy()

    pencere.configure(bg="#101D35")

    tk.Label(
        pencere,
        text="YOLCU BİLGİLERİ",
        font=("Arial", 25, "bold"),
        fg="white",
        bg="#101D35"
    ).pack(pady=20)

    ucus_bilgisi = (
        f"{secilen_ucus['hava_yolu']} | {secilen_ucus['ucus_no']}\n"
        f"{secilen_ucus['nereden']} → {secilen_ucus['nereye']}\n"
        f"{secilen_ucus['tarih']} - {secilen_ucus['saat']}\n"
        f"Fiyat: {secilen_ucus['fiyat']} TL"
    )

    tk.Label(
        pencere,
        text=ucus_bilgisi,
        font=("Arial", 13),
        fg="#C5D0E0",
        bg="#101D35",
        justify="center"
    ).pack(pady=10)

    alan = tk.Frame(pencere, bg="#101D35")
    alan.pack(pady=10)

    girisler = {}

    bilgiler = [
        "Ad (Test)",
        "Soyad (Test)",
        "TC Kimlik Numarası (Test)",
        "Doğum Tarihi (GG.AA.YYYY)"
    ]

    for bilgi in bilgiler:
        tk.Label(
            alan,
            text=bilgi,
            font=("Arial", 11),
            fg="white",
            bg="#101D35"
        ).pack(anchor="w", pady=(6, 3))

        giris = tk.Entry(
            alan,
            font=("Arial", 12),
            width=35
        )
        giris.pack()

        girisler[bilgi] = giris

    def bilgileri_kontrol_et():
        for bilgi, giris in girisler.items():
            if giris.get().strip() == "":
                messagebox.showwarning(
                    "Eksik Bilgi",
                    bilgi + " alanını doldurunuz."
                )
                return

        test_tc = girisler[
            "TC Kimlik Numarası (Test)"
        ].get().strip()

        if not test_tc.isdigit() or len(test_tc) != 11:
            messagebox.showwarning(
                "Hatalı Bilgi",
                "Test TC numarası 11 haneli olmalıdır."
            )
            return

        dogum_tarihi = girisler[
            "Doğum Tarihi (GG.AA.YYYY)"
        ].get().strip()

        try:
            tarih = datetime.strptime(
                dogum_tarihi,
                "%d.%m.%Y"
            )

            if tarih.date() >= datetime.today().date():
                messagebox.showwarning(
                    "Hatalı Bilgi",
                    "Geçerli bir doğum tarihi girin."
                )
                return

        except ValueError:
            messagebox.showwarning(
                "Hatalı Bilgi",
                "Doğum tarihini GG.AA.YYYY biçiminde girin."
            )
            return

        yolcu = {
            "ad": girisler["Ad (Test)"].get().strip(),
            "soyad": girisler["Soyad (Test)"].get().strip(),
            "dogum_tarihi": dogum_tarihi
        }

        kimlik_dogrulama_ekrani(yolcu)

    def kimlik_dogrulama_ekrani(yolcu):
        for widget in pencere.winfo_children():
            widget.destroy()

        pencere.configure(bg="#101D35")

        tk.Label(
            pencere,
            text="KİMLİK DOĞRULAMA",
            font=("Arial", 25, "bold"),
            fg="white",
            bg="#101D35"
        ).pack(pady=50)

        tk.Label(
            pencere,
            text="Yolcu bilgileriniz kontrol ediliyor.",
            font=("Arial", 13),
            fg="white",
            bg="#101D35"
        ).pack(pady=10)

        tk.Label(
            pencere,
            text="Bu işlem eğitim amaçlı bir simülasyondur.",
            font=("Arial", 10),
            fg="#AAB8D0",
            bg="#101D35"
        ).pack(pady=10)

        odemeye_gec_butonu = tk.Button(
            pencere,
            text="ÖDEMEYE GEÇ",
            font=("Arial", 12, "bold"),
            bg="#2878D0",
            fg="white",
            command=lambda: odeme_ekrani(yolcu)
        )

        def kimligi_dogrula():
            messagebox.showinfo(
                "Kimlik Doğrulama",
                "Kimlik doğrulama simülasyonu başarılı!"
            )

            odemeye_gec_butonu.pack(pady=15)

            dogrula_butonu.config(state="disabled")

        dogrula_butonu = tk.Button(
            pencere,
            text="KİMLİĞİ DOĞRULA",
            font=("Arial", 12, "bold"),
            bg="#2878D0",
            fg="white",
            command=kimligi_dogrula
        )
        dogrula_butonu.pack(pady=20)

    def odeme_ekrani(yolcu):
        for widget in pencere.winfo_children():
            widget.destroy()

        pencere.configure(bg="#101D35")

        tk.Label(
            pencere,
            text="BİLET ÖDEME",
            font=("Arial", 25, "bold"),
            fg="white",
            bg="#101D35"
        ).pack(pady=20)

        tk.Label(
            pencere,
            text=f"Ödenecek Tutar: {secilen_ucus['fiyat']} TL",
            font=("Arial", 17, "bold"),
            fg="white",
            bg="#101D35"
        ).pack(pady=10)

        tk.Label(
            pencere,
            text="TEST ÖDEME EKRANI - GERÇEK KART BİLGİSİ GİRMEYİN",
            font=("Arial", 10, "bold"),
            fg="#F0B45A",
            bg="#101D35"
        ).pack(pady=5)

        kart_alani = tk.Frame(pencere, bg="#101D35")
        kart_alani.pack(pady=10)

        kart_girisleri = {}

        kart_bilgileri = [
            "Kart Sahibi (Test)",
            "Kart Numarası (Test)",
            "Son Kullanma Tarihi (AA/YY)",
            "CVV (Test)"
        ]

        for bilgi in kart_bilgileri:
            tk.Label(
                kart_alani,
                text=bilgi,
                font=("Arial", 11),
                fg="white",
                bg="#101D35"
            ).pack(anchor="w", pady=(7, 3))

            giris = tk.Entry(
                kart_alani,
                font=("Arial", 12),
                width=35
            )

            if bilgi == "CVV (Test)":
                giris.config(show="*")

            giris.pack()
            kart_girisleri[bilgi] = giris

        def odemeyi_tamamla():
            kart_sahibi = kart_girisleri[
                "Kart Sahibi (Test)"
            ].get().strip()

            kart_no = kart_girisleri[
                "Kart Numarası (Test)"
            ].get().strip().replace(" ", "")

            son_kullanma = kart_girisleri[
                "Son Kullanma Tarihi (AA/YY)"
            ].get().strip()

            cvv = kart_girisleri[
                "CVV (Test)"
            ].get().strip()

            if not kart_sahibi or not kart_no or not son_kullanma or not cvv:
                messagebox.showwarning(
                    "Eksik Bilgi",
                    "Lütfen bütün test kartı alanlarını doldurun."
                )
                return

            if not kart_no.isdigit() or len(kart_no) != 16:
                messagebox.showwarning(
                    "Hatalı Kart",
                    "Test kart numarası 16 haneli olmalıdır."
                )
                return

            if not cvv.isdigit() or len(cvv) != 3:
                messagebox.showwarning(
                    "Hatalı CVV",
                    "Test CVV kodu 3 haneli olmalıdır."
                )
                return

            try:
                ay, yil = son_kullanma.split("/")
                ay = int(ay)
                yil = int(yil)

                if ay < 1 or ay > 12 or yil < 0 or yil > 99:
                    raise ValueError

                simdi = datetime.today()

                if (2000 + yil, ay) < (simdi.year, simdi.month):
                    messagebox.showwarning(
                        "Süresi Dolmuş Kart",
                        "Son kullanma tarihi geçmiş."
                    )
                    return

            except ValueError:
                messagebox.showwarning(
                    "Hatalı Tarih",
                    "Son kullanma tarihini AA/YY biçiminde girin."
                )
                return

            # Kart bilgileri saklanmaz ve gerçek ödeme yapılmaz.
            messagebox.showinfo(
                "Ödeme",
                "Test kartı bilgileri kontrol edildi.\n"
                "Ödeme simülasyonu başarılı!"
            )

            sonuc = bilet_pdf_olustur(
                secilen_ucus,
                yolcu
            )

            if sonuc:
                messagebox.showinfo(
                    "Bilet Oluşturuldu",
                    "PDF biletiniz başarıyla oluşturuldu."
                )
                ana_ekran()

        tk.Button(
            pencere,
            text="ÖDEMEYİ TAMAMLA VE BİLET OLUŞTUR",
            font=("Arial", 12, "bold"),
            bg="#2878D0",
            fg="white",
            command=odemeyi_tamamla
        ).pack(pady=20)

        tk.Button(
            pencere,
            text="GERİ DÖN",
            font=("Arial", 10),
            command=lambda: kimlik_dogrulama_ekrani(yolcu)
        ).pack(pady=5)

    tk.Button(
        pencere,
        text="DEVAM ET",
        font=("Arial", 12, "bold"),
        bg="#2878D0",
        fg="white",
        command=bilgileri_kontrol_et
    ).pack(pady=15)

    tk.Button(
        pencere,
        text="GERİ DÖN",
        font=("Arial", 10),
        command=ucus_ekrani
    ).pack(pady=5)


ana_ekran()
pencere.mainloop()


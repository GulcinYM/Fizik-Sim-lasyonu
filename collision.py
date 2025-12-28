import sys
from PyQt6.QtWidgets import (QWidget, QGridLayout, QFrame, QApplication, QComboBox,
                             QVBoxLayout, QLabel, QLineEdit, QPushButton,QGraphicsScene,
                             QGraphicsView, QGraphicsEllipseItem)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QBrush, QColor
import pymongo

class Collision(QWidget):
    def __init__(self):
        super().__init__()
        # Ana yerleşim düzenini (Grid) oluşturuyoruz
        duzen = QGridLayout(self)

        #MONGODB
        # MongoDB yerel sunucusuna bağlanıp "Fizik_Simülasyonu" veritabanını seçer.
        self.client = pymongo.MongoClient("mongodb://localhost:27017")
        self.db = self.client["Fizik_Simülasyonu"]
        self.collection = self.db["Değerler"]

        #ZAMANLAYICI
        # Belirli aralıklarla (16ms) animasyon fonksiyonunu tetikler
        self.timer = QTimer()
        self.timer.timeout.connect(self.animasyon)

        #SAHNE KISMI
        self.sahne = QGraphicsScene()
        self.view = QGraphicsView(self.sahne)
        self.sahne.setSceneRect(0,0,400,500) #sahne sınırı

        #TOPLAR
        self.v1_anlik = 0 # Top 1'in o anki hareket hızı
        self.v2_anlik = 0 # Top 2'in o anki hareket hızı
        self.top_1 = self.sahne.addEllipse(0,0,30,30) # 30x30 boyutunda yuvarlak
        self.top_1.setBrush(QBrush(QColor("red")))
        self.top_1.setPos(0,250) #top_1 sol kısımda
        self.top_2 = self.sahne.addEllipse(0, 0, 30, 30)
        self.top_2.setBrush(QBrush(QColor("blue")))
        self.top_2.setPos(380, 250) #top_2 sağ kısımda

        #SOL TARAF
        self.sol_cerceve = QFrame()
        self.sol_cerceve.setFrameShape(QFrame.Shape.Box)
        self.sol_cerceve.setLineWidth(2)
        duzen.addWidget(self.sol_cerceve, 0, 0)
        duzen.setColumnStretch(0, 2)  #Sütun 0'a 2 birim esneme ver(2/3 oran)

        # SOL TARAF EKLENTİLERİ
        sol_taraf = QVBoxLayout(self.sol_cerceve)
        #self.sol_cerceve.setLayout(sol_taraf)
        sol_taraf.addWidget(self.view) #Grafik alanını sol taraf kısmına ekledim.
        sol_taraf.addStretch() #Üste esnek bir boşluk ekle, bu boşluk etiketi aşağı itecektir
        self.sonuc_label = QLabel(" ")
        sol_taraf.addWidget(self.sonuc_label)

        #SAĞ TARAF
        self.sag_cerceve = QFrame()
        self.sag_cerceve.setFrameShape(QFrame.Shape.Box)
        self.sag_cerceve.setLineWidth(2)
        self.sag_cerceve.setStyleSheet("border: 2px solid white;")
        duzen.addWidget(self.sag_cerceve, 0, 2)
        duzen.setColumnStretch(2, 1)  #Sütun 2'ye 1 birim esneme ver(1/3 oran)

        #SAĞ TARAF EKLENTİLERİ
        sag_taraf = QVBoxLayout(self.sag_cerceve)
        #self.sag_cerceve.setLayout(sag_taraf)
        self.carpisma_turu = QComboBox()
        self.carpisma_turu.addItems(["Seçiniz","Esnek Çarpışma","Esnek Olmayan Çarpışma"])
        sag_taraf.addWidget(self.carpisma_turu)

        for i in range(2):
            bosluk = QLabel()
            bosluk.setStyleSheet("border: none;")
            sag_taraf.addWidget(bosluk)

        m1_label = QLabel("M1 kütlesini giriniz:")
        m1_label.setAlignment(Qt.AlignmentFlag.AlignTop)
        sag_taraf.addWidget(m1_label)
        self.m1_line = QLineEdit()
        self.m1_line.setPlaceholderText("Pozitif bir değer girin")
        sag_taraf.addWidget(self.m1_line)

        m2_label = QLabel("M2 kütlesini giriniz:")
        m2_label.setAlignment(Qt.AlignmentFlag.AlignTop)
        sag_taraf.addWidget(m2_label)
        self.m2_line = QLineEdit()
        self.m2_line.setPlaceholderText("Pozitif bir değer girin")
        sag_taraf.addWidget(self.m2_line)

        v1_label = QLabel("V1 hızını giriniz:")
        v1_label.setAlignment(Qt.AlignmentFlag.AlignTop)
        sag_taraf.addWidget(v1_label)
        self.v1_line = QLineEdit()
        self.v1_line.setPlaceholderText(" ")
        sag_taraf.addWidget(self.v1_line)

        v2_label = QLabel("V2 hızını giriniz:")
        v2_label.setAlignment(Qt.AlignmentFlag.AlignTop)
        sag_taraf.addWidget(v2_label)
        self.v2_line = QLineEdit()
        self.v2_line.setPlaceholderText("Negatif bir değer girin.(Yönü belirtir)")
        sag_taraf.addWidget(self.v2_line)
        sag_taraf.addStretch()

        hesapla = QPushButton("Hesapla")
        hesapla.clicked.connect(self.carpismayi_hesapla)
        sag_taraf.addWidget(hesapla)

        kaydet = QPushButton("Kaydet")
        kaydet.clicked.connect(self.kaydet)
        sag_taraf.addWidget(kaydet)

        temizle = QPushButton("Temizle")
        temizle.clicked.connect(self.ekrani_temizle)
        sag_taraf.addWidget(temizle)

        self.geri_butonu = QPushButton("⬅ Ana Menüye Dön")
        sag_taraf.addWidget(self.geri_butonu)

    #Fiziksel hesaplamaları yapar ve animasyonu başlatır.
    def carpismayi_hesapla(self):
        m1 = float(self.m1_line.text())
        m2 = float(self.m2_line.text())
        v1 = float(self.v1_line.text())
        v2 = float(self.v2_line.text())
        if m1 <= 0 or m2 <= 0:
            self.sonuc_label.setText("Kütle geçerli bir değer almalıdır.")
            return

        carpısma_tur = self.carpisma_turu.currentText()
        if carpısma_tur == "Seçiniz":
            self.sonuc_label.setText("Lütfen bir çarpışma türü seçiniz.")
            return

        elif carpısma_tur == "Esnek Çarpışma":
            payda = m1 + m2
            self.v1_son = ((m1 - m2) * v1 + 2 * m2 * v2) / payda
            self.v2_son = (2 * m1 * v1 + (m2 - m1) * v2) / payda
            mesaj = (f"Esnek Çarpışma Sonuçları:\n"
                     f"M1 son hızı (V1'): {self.v1_son:.2f} m/s\n"
                     f"M2 son hızı (V2'): {self.v2_son:.2f} m/s")
            self.sonuc_label.setText(mesaj)

        elif carpısma_tur == "Esnek Olmayan Çarpışma":
            toplam_kütle = m1 + m2
            toplam_momentum = (m1 * v1) + (m2 * v2)
            self.v_ort = toplam_momentum / toplam_kütle
            self.v1_son = self.v_ort
            self.v2_son = self.v_ort
            mesaj = (f"Esnek Olmayan Çarpışma Sonucu:\n"
                     f"Son ortak hız (V'): {self.v_ort:.2f} m/s\n"
                     f"Cisimler aynı hızla hareket eder.")
            self.sonuc_label.setText(mesaj)

        #Yapay zekadan aldım
        #Animasyon için başlangıç hızlarını atadım (0.2 yavaşlatma katsayısı)
        self.v1_anlik = v1 * 0.2
        self.v2_anlik = v2 * 0.2
        self.carpisma_oldu = False
        self.top_1.setPos(0, 250)
        self.top_2.setPos(380, 250)
        self.timer.start(16) # ~60 FPS hızında animasyonu başlat

    #Topların hareketini ve çarpışma anını konrtol eder.
    def animasyon(self):
        x1 = self.top_1.x()
        yeni_x1 = x1 + self.v1_anlik
        self.top_1.setPos(yeni_x1, 250)

        x2 = self.top_2.x()
        yeni_x2 = x2 + self.v2_anlik
        self.top_2.setPos(yeni_x2, 250)

        mesafe = abs(yeni_x2 - yeni_x1)
        if mesafe <= 30 and not self.carpisma_oldu:
            if self.carpisma_turu.currentText() == "Esnek Çarpışma":
                self.v1_anlik = self.v1_son * 0.2
                self.v2_anlik = self.v2_son * 0.2
            elif self.carpisma_turu.currentText() == "Esnek Olmayan Çarpışma":
                self.v1_anlik = self.v_ort * 0.2
                self.v2_anlik = self.v_ort *0.2
                self.top_2.setPos(yeni_x1 + 30, 250)
            self.carpisma_oldu = True
        #Sınırdan çıkarsa durdurması için
        if yeni_x1 > 380 or yeni_x1 < -10 or yeni_x2 > 380 or yeni_x2 < -10:
            self.timer.stop()
            print("Simülasyon Bitti!")
    #Tüm girişleri ve simülasyonu sıfırlar.
    def ekrani_temizle(self):
        self.timer.stop()
        self.v1_anlik = 0
        self.v2_anlik = 0
        self.carpisma_oldu = True #Animasyon tekrar başladığında eski çarpışma durumunun temiz kalmasını sağlar.
        self.m1_line.setText("")
        self.m2_line.setText("")
        self.v1_line.setText("")
        self.v2_line.setText("")
        self.top_1.setPos(0,250)
        self.top_2.setPos(380,250)
        self.sonuc_label.setText("Alanlar temizlendi.")
        self.carpisma_turu.setCurrentIndex(0) #Seçimi başa döndürür (Yapay Zeka)
        #Seçim kutusunu (ComboBox) en başa döndürüyorsunuz.

    #Sonuçları MongoDB ye kayıt eder.
    def kaydet(self):
        tur = self.carpisma_turu.currentText()
        if tur == "Esnek Çarpışma":
            self.record = {
                "Çarpışma türü": tur,
                "M1 kütlesi": float(self.m1_line.text()),
                "M2 kütlesi": float(self.m2_line.text()),
                "V1 ilk hızı": float(self.v1_line.text()),
                "V2 ilk hızı": float(self.v2_line.text()),
                "V1 son hızı": round(float(self.v1_son), 2),
                "V2 son hızı": round(float(self.v2_son), 2)
            }
        elif tur == "Esnek Olmayan Çarpışma":
            self.record = {
                "Çarpışma türü": tur,
                "M1 kütlesi": float(self.m1_line.text()),
                "M2 kütlesi": float(self.m2_line.text()),
                "V1 ilk hızı": float(self.v1_line.text()),
                "V2 ilk hızı": float(self.v2_line.text()),
                "Vort son hız": round(float(self.v_ort), 2)
            }
        self.collection.insert_one(self.record)
        print("Kayıt başarılı!")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ekran = Collision()
    ekran.show()
    sys.exit(app.exec())
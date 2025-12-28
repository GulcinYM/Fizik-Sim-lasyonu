import sys
import pymongo
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import QWidget, QApplication, QPushButton, QLineEdit, QMessageBox, QLabel, QFormLayout, QVBoxLayout
from PyQt6.QtCore import Qt

class Login(QWidget):
    def __init__(self):
        super().__init__()
        # Ana dikey yerleşim düzeni (Sayfa kenarlarındaki boşlukları 0 yaparak görselin tam oturmasını sağlar)
        self.ana_duzen = QVBoxLayout(self)
        self.ana_duzen.setContentsMargins(0,0,0,0)

        #Arka plan
        self.giris_ekranı = QWidget()
        self.giris_ekranı.setStyleSheet("""
            QWidget {
                background-image: url(ekran.png);
                background-repeat: no-repeat;
                background-size: cover;
                background-position: center;
            }
        """)

        #Form Düzeni
        # Elemanları alt alta ve düzenli bir formda tutar.
        duzen = QFormLayout(self.giris_ekranı)
        duzen.setFormAlignment(Qt.AlignmentFlag.AlignCenter)  #Elemanları merkeze toplar

        #MONGODB
        self.client = pymongo.MongoClient("mongodb://localhost:27017")
        self.db = self.client["Fizik_Simülasyonu"]
        self.collection = self.db["Users"]

        label1 = QLabel("Fizik")
        label1.setFont(QFont("Times New Roman", 50))
        label1.setStyleSheet("background: transparent; color: white;") #Arka planı şeffaf yapar.
        duzen.addRow(label1)

        label2 = QLabel("Simülasyonu")
        label2.setFont(QFont("Times New Roman", 50))
        label2.setStyleSheet("background: transparent; color: white;")
        duzen.addRow(label2)

        self.kullanici_adi = QLineEdit()
        self.kullanici_adi.setPlaceholderText("Kullanıcı Adı")
        self.kullanici_adi.setFixedSize(500,40)
        duzen.addRow(self.kullanici_adi)

        self.sifre = QLineEdit()
        self.sifre.setPlaceholderText("Şifre")
        self.sifre.setFixedSize(500,40)
        self.sifre.setEchoMode(QLineEdit.EchoMode.Password)# Yazılan şifreyi gizler.
        duzen.addRow(self.sifre)

        self.giris_butonu = QPushButton("Giriş Yap")
        self.giris_butonu.setFixedSize(500,40)
        self.giris_butonu.clicked.connect(self.kontrol_et)
        duzen.addRow(self.giris_butonu)

        self.kayit_ol_butonu = QPushButton("Kayıt Ol")
        self.kayit_ol_butonu.setFixedSize(500, 40)
        self.kayit_ol_butonu.clicked.connect(self.kayit_ol)
        duzen.addRow(self.kayit_ol_butonu)

        self.ana_duzen.addWidget(self.giris_ekranı)

    # Kullanıcının veritabanında olup olmadığını sorgular.
    def kontrol_et(self):
        kullanici_adi = self.kullanici_adi.text()
        sifre = self.sifre.text()
        kullanici = self.collection.find_one({"Kullanıcı Adı": kullanici_adi, "Şifre": sifre})
        return kullanici

    #Yeni kullanıcıyı kontrol eder ve veritabanına ekler.
    def kayit_ol(self):
        kullanici_adi = self.kullanici_adi.text()
        sifre = self.sifre.text()

        if kullanici_adi == "" or sifre == "":
            QMessageBox.warning(self, "Hata", "Lütfen tüm alanları doldurun!")
            return
        #Aynı isimde başka biri var mı diye kontrol eder.
        mevcut_kullanici = self.collection.find_one({"Kullanıcı Adı": kullanici_adi})

        if mevcut_kullanici:
            QMessageBox.warning(self, "Hata", "Bu kullanıcı adına sahip kullanıcı var!")
        else:
            yeni_kullanici = {"Kullanıcı Adı": kullanici_adi, "Şifre": sifre}
            self.collection.insert_one(yeni_kullanici)

            QMessageBox.information(self, "Başarılı", "Kayıt oluşturuldu!")
            self.kullanici_adi.clear()
            self.sifre.clear()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ekran = Login()
    ekran.show()
    sys.exit(app.exec())
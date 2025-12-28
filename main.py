import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QStackedWidget, QMessageBox
from window import Window
from collision import Collision
from login import Login

class Main(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Fizik Simülasyonu")
        self.setFixedSize(700, 600)

        # Sayfaları üst üste koyacağımız yığın yapısı
        self.sayfa_yigini = QStackedWidget()
        self.setCentralWidget(self.sayfa_yigini)

        # Sayfaları oluşturup yığına ekliyoruz
        self.giris_ekrani = Login()  # İndeks 0
        self.menu_ekrani = Window()  # İndeks 1
        self.sim_ekrani = Collision()  # İndeks 2

        self.sayfa_yigini.addWidget(self.giris_ekrani)
        self.sayfa_yigini.addWidget(self.menu_ekrani)
        self.sayfa_yigini.addWidget(self.sim_ekrani)

        # Butonların ne yapacağını burada bağlıyoruz
        self.baglantilari_yonet()

    def baglantilari_yonet(self):
        # Login ekranındaki giriş butonuna basınca kontrol fonksiyonuna git
        self.giris_ekrani.giris_butonu.clicked.connect(self.giris_yap)

        # Menü ekranındaki çarpışma butonuna basınca simülasyona git
        self.menu_ekrani.carpişma_butonu.clicked.connect(lambda: self.sayfa_yigini.setCurrentIndex(2))
        self.sim_ekrani.geri_butonu.clicked.connect(lambda: self.sayfa_yigini.setCurrentIndex(1))
    def giris_yap(self):
        kullanici = self.giris_ekrani.kontrol_et()
        if kullanici:
            # Başarılıysa menüye geç
            self.sayfa_yigini.setCurrentIndex(1)
        else:
            QMessageBox.warning(self, "Hata", "Kullanıcı adı veya şifre yanlış!")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ekran = Main()
    ekran.show()
    sys.exit(app.exec())
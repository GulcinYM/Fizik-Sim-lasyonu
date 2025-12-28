import sys
from PyQt6.QtWidgets import QLabel, QWidget, QApplication, QGridLayout, QPushButton, QVBoxLayout
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

class Window(QWidget):
    def __init__(self):
        super().__init__()
        # Ana Düzen: Tüm içerikleri dikey olarak hizalayan ana katman.
        self.ana_duzen = QVBoxLayout(self)
        self.ana_duzen.setContentsMargins(0,0,0,0)# Kenar boşluklarını sıfırlayarak tam ekran görüntüsü sağlar.

        # Menü Tasarımı Widget'ı: Arkaplan resmini taşıyacak olan özel widget.
        self.menu_tasarımı = QWidget()
        self.menu_tasarımı.setStyleSheet("""
            QWidget {
                background-image: url(ekran.png);
                background-repeat: no-repeat;
                background-size: cover;
                background-position: center;
            }
        """)
        # Grid Düzen (Izgara): Elemanları satır ve sütun şeklinde yerleştirmek için kullanılır.
        duzen = QGridLayout(self.menu_tasarımı)
        duzen.setAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop) # İçerikleri yatayda ortala ve üstten hizala.

        #LABEL
        label1 = QLabel("Konular")
        label1.setFont(QFont("Times New Roman", 50))
        label1.setAlignment(Qt.AlignmentFlag.AlignCenter)# Metni kendi içinde ortala.
        label1.setStyleSheet("background: transparent; color: white;")# Arkaplanı saydam, yazıyı beyaz yap.
        duzen.addWidget(label1, 0, 1)

        # Başlık ile butonlar arasında boşluk bırakmak için döngüyle boş labellar ekliyoruz.
        for i in range(2):
            bosluk = QLabel()
            bosluk.setStyleSheet("background: transparent;")
            duzen.addWidget(bosluk)

        #BUTTON
        self.carpişma_butonu = QPushButton("⚝  Çarpışmalar  ⚝")
        self.carpişma_butonu.setFont(QFont("Times New Roman", 20))
        self.carpişma_butonu.setStyleSheet("background: transparent; color: white;")
        duzen.addWidget(self.carpişma_butonu, 3, 1)

        self.atişlar_butonu = QPushButton("⚝  Atışlar  ⚝")
        self.atişlar_butonu.setFont(QFont("Times New Roman", 20))
        self.atişlar_butonu.setStyleSheet("background: transparent; color: white;")
        duzen.addWidget(self.atişlar_butonu, 4, 1)

        self.sarkac_butonu = QPushButton("⚝  Sarkaç Hareketi  ⚝")
        self.sarkac_butonu.setFont(QFont("Times New Roman", 20))
        self.sarkac_butonu.setStyleSheet("background: transparent; color: white;")
        duzen.addWidget(self.sarkac_butonu, 5, 1)

        self.direnc_butonu = QPushButton("⚝  Direnç  ⚝")
        self.direnc_butonu.setFont(QFont("Times New Roman", 20))
        self.direnc_butonu.setStyleSheet("background: transparent; color: white;")
        duzen.addWidget(self.direnc_butonu, 6, 1)

        self.patlamalar_butonu = QPushButton("⚝  Patlamalar  ⚝")
        self.patlamalar_butonu.setFont(QFont("Times New Roman", 20))
        self.patlamalar_butonu.setStyleSheet("background: transparent; color: white;")
        duzen.addWidget(self.patlamalar_butonu, 7, 1)

        self.ısı_butonu = QPushButton("⚝  Isı ve Sıcaklık  ⚝")
        self.ısı_butonu.setFont(QFont("Times New Roman", 20))
        self.ısı_butonu.setStyleSheet("background: transparent; color: white;")
        duzen.addWidget(self.ısı_butonu, 8, 1)

        # Tasarladığımız bu menü widget'ını ana düzene ekliyoruz.
        self.ana_duzen.addWidget(self.menu_tasarımı)

# Uygulamanın çalıştırıldığı ana blok
if __name__ == '__main__':
    app = QApplication(sys.argv)
    ekran = Window()
    ekran.show()
    app.exec()# Uygulama kapandığında sistemin temiz çıkış yapmasını sağlar.
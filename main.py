import sys
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from Encrypt import *
from Decrypt import *
from KeyRelated import *

import pygame
pygame.init()
screen = pygame.display.set_mode()
w,h = screen.get_size()
pygame.quit()

WIDTH, HEIGHT = 600, 400

class Fenetre(QWidget):
    def __init__(self):
        QWidget.__init__(self)
        self.setWindowIcon(QIcon('AESLogo.webp'))
        self.setWindowTitle("AES - Arthur Encryption Algorithm")
        self.setGeometry(w//2-WIDTH//2, h//2-HEIGHT//2-100, WIDTH, HEIGHT)
        self.titleLabel = QLabel(self)

        self.setAutoFillBackground(True)
        p = self.palette()
        p.setColor(self.backgroundRole(), Qt.white) # type: ignore
        self.setPalette(p)

        self.clipboard = QApplication.clipboard()

        self.titleLabel.setText("AES -- Encryption Interface")
        self.titleLabel.setGeometry(WIDTH//4, 10, WIDTH//2, 40)
        self.titleLabel.setFont(QFont('Arial', 12))
        self.titleLabel.setAlignment(Qt.AlignHCenter) # type: ignore

        self.entryMessage = QTextEdit(self)
        self.entryMessage.setGeometry(WIDTH//12, HEIGHT//2-HEIGHT//5, 220, 90)
        self.entryMessage.setPlaceholderText("Enter a message to encrypt...")

        self.entryKey = QTextEdit(self)
        self.entryKey.setGeometry(WIDTH-WIDTH//12-220, HEIGHT//2-HEIGHT//5, 220, 60)
        self.entryKey.setPlaceholderText("Enter a key for encryption (256 chars long)...\nLeave empty to generate a new one!")

        self.keyLabel = QLabel("Copy key used", parent=self)
        self.keyLabel.setGeometry(WIDTH-WIDTH//12-220, HEIGHT//2-15, 220, 20)
        self.keyLabel.setCursor(Qt.PointingHandCursor)
        self.keyLabel.setAlignment(Qt.AlignHCenter)
        self.keyLabel.setStyleSheet("color: blue; text-decoration: underline")
        self.keyLabel.hide()

        self.cryptedLabel = QLabel("Copy crypted string", parent=self)
        self.cryptedLabel.setGeometry(WIDTH-WIDTH//12-220, HEIGHT//2+5, 220, 20)
        self.cryptedLabel.setCursor(Qt.PointingHandCursor)
        self.cryptedLabel.setAlignment(Qt.AlignHCenter)
        self.cryptedLabel.setStyleSheet("color: blue; text-decoration: underline")
        self.cryptedLabel.hide()

        self.bothCopyLabel = QLabel("Copy both key and crypted string", parent=self)
        self.bothCopyLabel.setGeometry(WIDTH-WIDTH//12-220, HEIGHT//2+25, 220, 20)
        self.bothCopyLabel.setCursor(Qt.PointingHandCursor)
        self.bothCopyLabel.setAlignment(Qt.AlignHCenter)
        self.bothCopyLabel.setStyleSheet("color: blue; text-decoration: underline")
        self.bothCopyLabel.hide()

        self.bothCopyLabelD = QLabel("Copy both key and decrypted string", parent=self)
        self.bothCopyLabelD.setGeometry(WIDTH-WIDTH//12-220, HEIGHT//2+25, 220, 20)
        self.bothCopyLabelD.setCursor(Qt.PointingHandCursor)
        self.bothCopyLabelD.setAlignment(Qt.AlignHCenter)
        self.bothCopyLabelD.setStyleSheet("color: blue; text-decoration: underline")
        self.bothCopyLabelD.hide()

        self.decryptedLabel = QLabel("Copy decrypted string", parent=self)
        self.decryptedLabel.setGeometry(WIDTH-WIDTH//12-220, HEIGHT//2+5, 220, 20)
        self.decryptedLabel.setCursor(Qt.PointingHandCursor)
        self.decryptedLabel.setAlignment(Qt.AlignHCenter)
        self.decryptedLabel.setStyleSheet("color: blue; text-decoration: underline")
        self.decryptedLabel.hide()

        self.encryptButton = QPushButton("Encrypt message", parent=self)
        self.encryptButton.setGeometry(WIDTH//2-100, HEIGHT//2+HEIGHT//5, 200, 40)
        self.encryptButton.clicked.connect(self.encrypt)

        self.decryptButton = QPushButton("Decrypt message", parent=self)
        self.decryptButton.setGeometry(WIDTH//2-100, HEIGHT//2+HEIGHT//5, 200, 40)
        self.decryptButton.clicked.connect(self.decrypt)
        self.decryptButton.hide()

        self.switch = QCheckBox("Decrypt", parent=self)
        self.switch.setGeometry(WIDTH//2-20, HEIGHT//2+HEIGHT//9, 60, 40)
        self.switch.clicked.connect(self.switcher)

        self.info_label = QLabel(self)
        self.info_label.setGeometry(0, HEIGHT//2+HEIGHT//9+80+10, WIDTH, 20)
        self.info_label.setAlignment(Qt.AlignHCenter)

    def switcher(self):
        self.keyLabel.hide()
        self.cryptedLabel.hide()
        self.decryptedLabel.hide()
        self.bothCopyLabel.hide()
        self.bothCopyLabelD.hide()

        self.entryMessage.setText("")

        if self.decryptButton.isVisible():
            self.decryptButton.hide()
            self.encryptButton.show()

            self.entryMessage.setPlaceholderText("Enter a message to encrypt...")
            self.entryKey.setPlaceholderText("Enter a key for encryption (256 chars long)...\nLeave empty to generate a new one!")

        else:
            self.decryptButton.show()
            self.encryptButton.hide()

            self.entryMessage.setPlaceholderText("Enter a message to decrypt...")
            self.entryKey.setPlaceholderText("Enter a key for decryption (256 chars long)...")

    def encrypt(self):
        message = str(self.entryMessage.toPlainText())
        key = str(self.entryKey.toPlainText())

        self.KeyGen = KeyRelated(key)

        if key == "":
            self.KeyGen.key = self.KeyGen.generate_new_key()

        self.keyLabel.mousePressEvent = self.copy_key

        self.cryptedLabel.mousePressEvent = self.copy_crypted

        self.bothCopyLabel.mousePressEvent = self.both_copy

        QTimer.singleShot(7000, lambda: self.info_label.setText(""))

        try:
            Encryptor = AES_ENCRYPTOR(self.KeyGen)
            self.crypted = Encryptor.encrypt(message)
            self.cryptedLabel.show()
            self.keyLabel.show()
            self.bothCopyLabel.show()
        except Exception:
            self.info_label.setText("An error has occured, check your key and message.")
            self.keyLabel.hide()
            self.cryptedLabel.hide()
            self.decryptedLabel.hide()
            self.bothCopyLabel.hide()
            QTimer.singleShot(7000, lambda: self.info_label.setText(""))

    def both_copy(self, event):
        QApplication.clipboard().setText("Key used: " + self.KeyGen.key + "\nCrypted string: " + self.crypted)
        self.info_label.setText("Key used and crypted string copied!")

    def both_copyD(self, event):
        QApplication.clipboard().setText("Key used:\n" + self.KeyGen.key + "\nDecrypted string:\n" + self.decrypted)
        self.info_label.setText("Key used and decrypted string copied!")

    def copy_crypted(self, event):
        QApplication.clipboard().setText(self.crypted)
        self.info_label.setText("Crypted string copied!")

    def copy_decrypted(self, event):
        QApplication.clipboard().setText(self.decrypted)
        self.info_label.setText("Decrypted string copied!")

    def copy_key(self, event):
        QApplication.clipboard().setText(self.KeyGen.key)
        self.info_label.setText("Key used copied!")

    def decrypt(self):
        message = str(self.entryMessage.toPlainText())
        key = str(self.entryKey.toPlainText())
        if key == "":
            self.info_label.setText("Must enter a key to decrypt.")
            QTimer.singleShot(7000, lambda: self.info_label.setText(""))

        self.keyLabel.mousePressEvent = self.copy_key

        self.decryptedLabel.mousePressEvent = self.copy_decrypted

        self.bothCopyLabelD.mousePressEvent = self.both_copyD

        QTimer.singleShot(7000, lambda: self.info_label.setText(""))

        KeyGen = KeyRelated(key)

        try:
            Decryptor = AES_DECRYPTOR(KeyGen)
            self.decrypted = Decryptor.decrypt(message)
            self.keyLabel.show()
            self.decryptedLabel.show()
            self.bothCopyLabelD.show()
        except Exception:
            self.info_label.setText("An error has occured, check your key and message.")
            self.keyLabel.hide()
            self.cryptedLabel.hide()
            self.decryptedLabel.hide()
            self.bothCopyLabelD.hide()
            QTimer.singleShot(7000, lambda: self.info_label.setText(""))

app = QApplication.instance()
if not app:
    app = QApplication(sys.argv)

fen = Fenetre()
fen.show()

app.exec_()
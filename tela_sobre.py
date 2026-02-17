from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_TelaSobre(object):
    def setupUi(self, TelaSobre):
        TelaSobre.setObjectName("TelaSobre")
        TelaSobre.resize(1200, 800)
        TelaSobre.setMinimumSize(QtCore.QSize(1200, 800))
        self.vboxlayout = QtWidgets.QVBoxLayout(TelaSobre)
        self.vboxlayout.setObjectName("vboxlayout")
        self.titulo_sobre = QtWidgets.QLabel(TelaSobre)
        self.titulo_sobre.setStyleSheet("font-size: 18pt; font-weight: bold; padding: 20px;")
        self.titulo_sobre.setAlignment(QtCore.Qt.AlignCenter)
        self.titulo_sobre.setObjectName("titulo_sobre")
        self.vboxlayout.addWidget(self.titulo_sobre)
        self.frame = QtWidgets.QFrame(TelaSobre)
        self.frame.setObjectName("frame")
        self.hboxlayout = QtWidgets.QHBoxLayout(self.frame)
        self.hboxlayout.setObjectName("hboxlayout")
        self.foto1 = QtWidgets.QLabel(self.frame)
        self.foto1.setMinimumSize(QtCore.QSize(120, 120))
        self.foto1.setMaximumSize(QtCore.QSize(140, 140))
        self.foto1.setText("")
        self.foto1.setPixmap(QtGui.QPixmap("imagens/foto1.jpeg"))
        self.foto1.setScaledContents(True)
        self.foto1.setAlignment(QtCore.Qt.AlignCenter)
        self.foto1.setObjectName("foto1")
        self.hboxlayout.addWidget(self.foto1)
        self.vboxlayout1 = QtWidgets.QVBoxLayout()
        self.vboxlayout1.setObjectName("vboxlayout1")
        self.nome1 = QtWidgets.QLabel(self.frame)
        self.nome1.setWordWrap(True)
        self.nome1.setObjectName("nome1")
        self.vboxlayout1.addWidget(self.nome1)
        self.email1 = QtWidgets.QLabel(self.frame)
        self.email1.setStyleSheet("<a href=\"mailto:rafaelly2856@email.com\">exemplo@email.com</a>\n"
                                  "")
        self.email1.setOpenExternalLinks(True)
        self.email1.setTextInteractionFlags(QtCore.Qt.TextBrowserInteraction)
        self.email1.setObjectName("email1")
        self.vboxlayout1.addWidget(self.email1)
        self.hboxlayout.addLayout(self.vboxlayout1)
        self.vboxlayout.addWidget(self.frame)
        self.frame1 = QtWidgets.QFrame(TelaSobre)
        self.frame1.setObjectName("frame1")
        self.hboxlayout1 = QtWidgets.QHBoxLayout(self.frame1)
        self.hboxlayout1.setObjectName("hboxlayout1")
        self.foto2 = QtWidgets.QLabel(self.frame1)
        self.foto2.setMinimumSize(QtCore.QSize(120, 120))
        self.foto2.setMaximumSize(QtCore.QSize(140, 140))
        self.foto2.setText("")
        self.foto2.setPixmap(QtGui.QPixmap("imagens/foto2.png"))
        self.foto2.setScaledContents(True)
        self.foto2.setAlignment(QtCore.Qt.AlignCenter)
        self.foto2.setObjectName("foto2")
        self.hboxlayout1.addWidget(self.foto2)
        self.vboxlayout2 = QtWidgets.QVBoxLayout()
        self.vboxlayout2.setObjectName("vboxlayout2")
        self.nome2 = QtWidgets.QLabel(self.frame1)
        self.nome2.setObjectName("nome2")
        self.vboxlayout2.addWidget(self.nome2)
        self.email2 = QtWidgets.QLabel(self.frame1)
        self.email2.setWordWrap(True)
        self.email2.setOpenExternalLinks(True)
        self.email2.setTextInteractionFlags(QtCore.Qt.TextBrowserInteraction)
        self.email2.setObjectName("email2")
        self.vboxlayout2.addWidget(self.email2)
        self.hboxlayout1.addLayout(self.vboxlayout2)
        self.vboxlayout.addWidget(self.frame1)
        self.frame2 = QtWidgets.QFrame(TelaSobre)
        self.frame2.setObjectName("frame2")
        self.hboxlayout2 = QtWidgets.QHBoxLayout(self.frame2)
        self.hboxlayout2.setObjectName("hboxlayout2")
        self.foto3 = QtWidgets.QLabel(self.frame2)
        self.foto3.setMinimumSize(QtCore.QSize(120, 120))
        self.foto3.setMaximumSize(QtCore.QSize(140, 140))
        self.foto3.setText("")
        self.foto3.setPixmap(QtGui.QPixmap("imagens/foto3eu.png"))
        self.foto3.setScaledContents(True)
        self.foto3.setAlignment(QtCore.Qt.AlignCenter)
        self.foto3.setObjectName("foto3")
        self.hboxlayout2.addWidget(self.foto3)
        self.vboxlayout3 = QtWidgets.QVBoxLayout()
        self.vboxlayout3.setObjectName("vboxlayout3")
        self.nome3 = QtWidgets.QLabel(self.frame2)
        self.nome3.setObjectName("nome3")
        self.vboxlayout3.addWidget(self.nome3)
        self.email3 = QtWidgets.QLabel(self.frame2)
        self.email3.setWordWrap(True)
        self.email3.setOpenExternalLinks(True)
        self.email3.setObjectName("email3")
        self.vboxlayout3.addWidget(self.email3)
        self.hboxlayout2.addLayout(self.vboxlayout3)
        self.vboxlayout.addWidget(self.frame2)
        self.botao_voltar = QtWidgets.QPushButton(TelaSobre)
        self.botao_voltar.setStyleSheet("QPushButton {\n"
                                        "    background-color: #AA4432;\n"
                                        "    color: white;\n"
                                        "    border: 2px solid #f97316;\n"
                                        "    border-radius: 8px;\n"
                                        "    padding: 8px 18px;\n"
                                        "    font-size: 14px;\n"
                                        "    font-weight: 500;\n"
                                        "}\n"
                                        "\n"
                                        "QPushButton:hover {\n"
                                        "    background-color: #f97316;\n"
                                        "    color: white;\n"
                                        "}\n"
                                        "\n"
                                        "QPushButton:pressed {\n"
                                        "    background-color: #ea580c;\n"
                                        "    color: white;\n"
                                        "}\n"
                                        "")
        self.botao_voltar.setObjectName("botao_voltar")
        self.vboxlayout.addWidget(self.botao_voltar)
        self.vboxlayout.setStretch(1, 1)
        self.vboxlayout.setStretch(2, 1)
        self.vboxlayout.setStretch(3, 1)

        self.retranslateUi(TelaSobre)
        QtCore.QMetaObject.connectSlotsByName(TelaSobre)

        # Conectar o botão "Voltar" para fechar a janela
        self.botao_voltar.clicked.connect(TelaSobre.close)

    def retranslateUi(self, TelaSobre):
        _translate = QtCore.QCoreApplication.translate
        TelaSobre.setWindowTitle(_translate("TelaSobre", "Sobre"))
        TelaSobre.setStyleSheet(_translate("TelaSobre", "\n"
                                                        "    QWidget {\n"
                                                        "        background-color: #0f0f14;\n"
                                                        "        color: white;\n"
                                                        "        font-family: Segoe UI;\n"
                                                        "    }\n"
                                                        "\n"
                                                        "    QFrame {\n"
                                                        "        background-color: #161625;\n"
                                                        "        border-radius: 14px;\n"
                                                        "    }\n"
                                                        "\n"
                                                        "    QLabel#labelTitulo {\n"
                                                        "        font-size: 30px;\n"
                                                        "        font-weight: bold;\n"
                                                        "    }\n"
                                                        "\n"
                                                        "    QLabel.nome {\n"
                                                        "        font-size: 20px;\n"
                                                        "        font-weight: bold;\n"
                                                        "    }\n"
                                                        "\n"
                                                        "    QLabel.desc {\n"
                                                        "        font-size: 14px;\n"
                                                        "        color: #cfcfcf;\n"
                                                        "    }\n"
                                                        "\n"
                                                        "    QLabel.foto {\n"
                                                        "        background-color: #2a2a3d;\n"
                                                        "        border-radius: 10px;\n"
                                                        "    }\n"
                                                        "   "))
        self.titulo_sobre.setText(_translate("TelaSobre", "Sobre Nós"))
        self.foto1.setProperty("property", _translate("TelaSobre", "foto"))
        self.nome1.setText(_translate("TelaSobre", "Rafaelly Dantas Jales Simonal: Responsável pelo design"))
        self.nome1.setProperty("property", _translate("TelaSobre", "desc"))
        self.email1.setText(_translate("TelaSobre",
                                       "<a href=\"https://mail.google.com/mail/?view=cm&fs=1&to=rafaelly2856@gmail.com\">\n"
                                       "   rafaelly2856@gmail.com\n"
                                       "</a>\n"
                                       ""))
        self.email1.setProperty("property", _translate("TelaSobre", "nome"))
        self.foto2.setProperty("property", _translate("TelaSobre", "foto"))
        self.nome2.setText(_translate("TelaSobre", "Maria Eduarda dos Santos Saraiva"))
        self.nome2.setProperty("property", _translate("TelaSobre", "nome"))
        self.email2.setText(_translate("TelaSobre",
                                       "<a href=\"https://mail.google.com/mail/?view=cm&fs=1&to=eduardamari4mel@gmail.com\">\n"
                                       "  eduardamari4mel@gmail.com\n"
                                       "</a>\n"
                                       ""))
        self.email2.setProperty("property", _translate("TelaSobre", "desc"))
        self.foto3.setProperty("property", _translate("TelaSobre", "foto"))
        self.nome3.setText(_translate("TelaSobre", "Aline Evellin da silva"))
        self.nome3.setProperty("property", _translate("TelaSobre", "nome"))
        self.email3.setText(_translate("TelaSobre",
                                       "<a href=\"https://mail.google.com/mail/?view=cm&fs=1&to=alineevellin64@gmail.com\">\n"
                                       "  alineevellin64@gmail.com\n"
                                       "</a>\n"
                                       ""))
        self.email3.setProperty("property", _translate("TelaSobre", "desc"))
        self.botao_voltar.setText(_translate("TelaSobre", "VOLTAR"))


if __name__ == "__main__":
    import sys

    app = QtWidgets.QApplication(sys.argv)
    TelaSobre = QtWidgets.QWidget()
    ui = Ui_TelaSobre()
    ui.setupUi(TelaSobre)
    TelaSobre.show()
    sys.exit(app.exec_())
from PyQt5 import QtCore, QtGui, QtWidgets
import mariadb
from PyQt5.QtWidgets import QMessageBox

class Ui_Menu(object):
    def __init__(self, id_cliente=None):
        self.id_cliente = id_cliente
        self.janelas = []

    def setupUi(self, MainWindow):
        self.MainWindow = MainWindow
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1200, 800)
        MainWindow.setMinimumSize(QtCore.QSize(1200, 800))
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        font = QtGui.QFont()
        font.setFamily("Poppins")
        self.centralwidget.setFont(font)
        self.centralwidget.setStyleSheet(
            "QPushButton {\n"
            " background-color: transparent;\n"
            " color: white;\n"
            " font-size: 14px;\n"
            " padding: 6px 14px;\n"
            " border: 2px solid #FF7A18;\n"
            " border-radius: 10px;\n"
            "}\n"
            "QPushButton:hover {\n"
            " background-color: #FF7A18;\n"
            " color: #0E1625;\n"
            "}\n"
            "QPushButton:pressed {\n"
            " background-color: #FF9B4A;\n"
            "}"
        )
        self.centralwidget.setObjectName("centralwidget")
        self.gridLayout = QtWidgets.QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName("gridLayout")

        self.frame_header = QtWidgets.QFrame(self.centralwidget)
        self.frame_header.setFixedHeight(221)
        self.frame_header.setStyleSheet("background-color:#0f172a; border: none;")
        self.hboxlayout1 = QtWidgets.QHBoxLayout(self.frame_header)
        self.hboxlayout1.setContentsMargins(0, 0, 0, 0)
        self.hboxlayout1.setSpacing(0)
        self.menubar = QtWidgets.QFrame(self.frame_header)
        self.layout_imagem = QtWidgets.QVBoxLayout(self.menubar)
        self.layout_imagem.setContentsMargins(0, 0, 0, 0)
        self.label_2 = QtWidgets.QLabel(self.menubar)
        self.label_2.setPixmap(QtGui.QPixmap("imagens/bannerinicio.png"))
        self.label_2.setScaledContents(True)
        self.label_2.setAlignment(QtCore.Qt.AlignCenter)
        self.layout_imagem.addWidget(self.label_2)
        self.hboxlayout1.addWidget(self.menubar)
        self.gridLayout.addWidget(self.frame_header, 0, 0, 1, 1)
        self.frame_banner = QtWidgets.QFrame(self.centralwidget)
        self.frame_banner.setStyleSheet("background-color:#1e293b; color:white;")
        self.vboxlayout1 = QtWidgets.QVBoxLayout(self.frame_banner)
        self.label4 = QtWidgets.QLabel(self.frame_banner)
        self.label4.setStyleSheet("font: 21pt \"Poppins\";")
        self.label4.setAlignment(QtCore.Qt.AlignCenter)
        self.vboxlayout1.addWidget(self.label4)

        self.hboxlayout2 = QtWidgets.QHBoxLayout()
        self.lineEdit = QtWidgets.QLineEdit(self.frame_banner)
        self.hboxlayout2.addWidget(self.lineEdit)
        self.pushButton1 = QtWidgets.QPushButton(self.frame_banner)
        self.pushButton1.setStyleSheet(
            "QPushButton { background-color: #AA4432; color: black; border: 2px solid #f97316; border-radius: 8px; padding: 8px 18px; font-size: 14px; font-weight: 500; }"
            "QPushButton:hover { background-color: #f97316; color: white; }"
            "QPushButton:pressed { background-color: #ea580c; color: white; }"
        )
        self.hboxlayout2.addWidget(self.pushButton1)
        self.vboxlayout1.addLayout(self.hboxlayout2)
        self.gridLayout.addWidget(self.frame_banner, 1, 0, 1, 1)

        self.hboxlayout = QtWidgets.QHBoxLayout()
        self.gridlayout = QtWidgets.QGridLayout()
        self.acao = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.drama = QtWidgets.QPushButton(self.centralwidget)
        self.terror = QtWidgets.QPushButton(self.centralwidget)

        for btn in [self.acao, self.pushButton, self.drama, self.terror]:
            btn.setStyleSheet(
                "QPushButton { background-color: #AA4432; color: black; border: 2px solid #f97316; border-radius: 8px; padding: 8px 18px; font-size: 14px; font-weight: 500; }"
                "QPushButton:hover { background-color: #f97316; color: white; }"
                "QPushButton:pressed { background-color: #ea580c; color: white; }"
            )
        self.gridlayout.addWidget(self.acao, 0, 0)
        self.gridlayout.addWidget(self.pushButton, 1, 0)
        self.gridlayout.addWidget(self.drama, 0, 1)
        self.gridlayout.addWidget(self.terror, 1, 1)
        self.hboxlayout.addLayout(self.gridlayout)

        self.frame = QtWidgets.QFrame(self.centralwidget)
        self.vboxlayout = QtWidgets.QVBoxLayout(self.frame)
        self.label = QtWidgets.QLabel(self.frame)
        self.label1 = QtWidgets.QLabel(self.frame)
        self.label2 = QtWidgets.QLabel(self.frame)
        self.label3 = QtWidgets.QLabel(self.frame)
        for l in [self.label, self.label1, self.label2, self.label3]:
            l.setStyleSheet("background-color: rgb(170, 68, 50);")
            self.vboxlayout.addWidget(l)
        self.hboxlayout.addWidget(self.frame)
        self.gridLayout.addLayout(self.hboxlayout, 2, 0, 1, 1)

        self.frame1 = QtWidgets.QFrame(self.centralwidget)
        self.frame1.setStyleSheet("background-color:#0f172a; color:white;")
        self.pushButton2 = QtWidgets.QPushButton(self.frame1)
        self.pushButton_2 = QtWidgets.QPushButton(self.frame1)
        self.pushButton_3 = QtWidgets.QPushButton(self.frame1)
        self.pushButton2.setGeometry(QtCore.QRect(180, 76, 261, 41))
        self.pushButton_2.setGeometry(QtCore.QRect(470, 76, 261, 41))
        self.pushButton_3.setGeometry(QtCore.QRect(760, 76, 261, 41))

        for btn in [self.pushButton2, self.pushButton_2, self.pushButton_3]:
            btn.setStyleSheet(
                "QPushButton { background-color: #AA4432; color: black; border: 2px solid #f97316; border-radius: 8px; padding: 8px 18px; font-size: 14px; font-weight: 500; }"
                "QPushButton:hover { background-color: #f97316; color: white; }"
                "QPushButton:pressed { background-color: #ea580c; color: white; }"
            )

        self.gridLayout.addWidget(self.frame1, 3, 0, 1, 1)
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        self.pushButton2.clicked.connect(self.abrir_tela_login)
        self.pushButton_2.clicked.connect(self.abrir_tela_sobre)
        self.pushButton_3.clicked.connect(self.fechar_programa)
        self.drama.clicked.connect(self.abrir_filme_suspense)
        self.terror.clicked.connect(self.abrir_filme_terror)
        self.acao.clicked.connect(self.abrir_filme_acao)
        self.pushButton.clicked.connect(self.abrir_filme_animacao)
        self.pushButton1.clicked.connect(self.pesquisar_filme)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Ingressos Online"))
        self.label4.setText(_translate("MainWindow", "<html><head/><body><p align=\"center\"><span style=\" font-size:21pt;\">Encontre seu Filme</span></p></body></html>"))
        self.pushButton1.setText(_translate("MainWindow", "Buscar"))
        self.acao.setText(_translate("MainWindow", "Filmes de ação"))
        self.pushButton.setText(_translate("MainWindow", "Filmes de Animação"))
        self.drama.setText(_translate("MainWindow", "Filmes de Suspense"))
        self.terror.setText(_translate("MainWindow", "Filmes de Terror"))
        self.label.setText(_translate("MainWindow", "<html><head/><body><p align=\"center\"><span style=\" font-size:12pt; font-weight:600;\">Próximos Eventos</span></p></body></html>"))
        self.label1.setText(_translate("MainWindow", "Stand-up - 28/07"))
        self.label2.setText(_translate("MainWindow", "Expo Tech - 02/08"))
        self.label3.setText(_translate("MainWindow", "Balada - 10/08"))
        self.pushButton2.setText(_translate("MainWindow", "Entrar"))
        self.pushButton_2.setText(_translate("MainWindow", "Sobre Nós"))
        self.pushButton_3.setText(_translate("MainWindow", "Fechar"))

    def abrir_tela_sobre(self):
        from tela_sobre import Ui_TelaSobre
        janela = QtWidgets.QWidget()
        ui = Ui_TelaSobre()
        ui.setupUi(janela)
        self.janelas.append(janela)
        janela.show()

    def abrir_tela_login(self):
        from login import Ui_LoginWindow
        self.tela_login = QtWidgets.QMainWindow()
        self.ui_login = Ui_LoginWindow()
        self.ui_login.setupUi(self.tela_login)
        self.tela_login.show()
        self.MainWindow.close()

    def fechar_programa(self):
        self.MainWindow.close()

    def abrir_filme_suspense(self):
        try:
            from filme1 import Ui_DetalhesWindow
            self.nova_janela = QtWidgets.QMainWindow()
            self.ui_filme = Ui_DetalhesWindow(self.id_cliente)
            self.ui_filme.setupUi(self.nova_janela)
            self.janelas.append(self.nova_janela)
            self.nova_janela.show()
        except Exception as e:
            QMessageBox.critical(self.MainWindow, "Erro ao Abrir", f"Erro no arquivo filme1.py: {e}")

    def abrir_filme_terror(self):
        try:
            from filme2 import Ui_DetalhesWindow
            self.nova_janela2 = QtWidgets.QMainWindow()
            self.ui_filme2 = Ui_DetalhesWindow(self.id_cliente)
            self.ui_filme2.setupUi(self.nova_janela2)
            self.janelas.append(self.nova_janela2)
            self.nova_janela2.show()
        except Exception as e:
            QMessageBox.critical(self.MainWindow, "Erro ao Abrir", f"Erro no arquivo filme2.py: {e}")

    def abrir_filme_acao(self):
        try:
            from filme3 import Ui_DetalhesWindow
            self.nova_janela3 = QtWidgets.QMainWindow()
            self.ui_filme3 = Ui_DetalhesWindow(self.id_cliente)
            self.ui_filme3.setupUi(self.nova_janela3)
            self.janelas.append(self.nova_janela3)
            self.nova_janela3.show()
        except Exception as e:
            QMessageBox.critical(self.MainWindow, "Erro ao Abrir", f"Erro no arquivo filme3.py: {e}")

    def abrir_filme_animacao(self):
        try:
            from filme4 import Ui_DetalhesWindow
            self.nova_janela4 = QtWidgets.QMainWindow()
            self.ui_filme4 = Ui_DetalhesWindow(self.id_cliente)
            self.ui_filme4.setupUi(self.nova_janela4)
            self.janelas.append(self.nova_janela4)
            self.nova_janela4.show()
        except Exception as e:
            QMessageBox.critical(self.MainWindow, "Erro ao Abrir", f"Erro no arquivo filme4.py: {e}")

    def pesquisar_filme(self):
        termo = self.lineEdit.text().strip().lower()

        if not termo:
            QMessageBox.warning(self.MainWindow, "Atenção", "Digite um filme ou gênero.")
            return

        conexao = None
        try:
            conexao = mariadb.connect(
                host="localhost",
                user="root",
                password="",
                database="cinema"
            )
            cursor = conexao.cursor()

            cursor.execute("SELECT titulo FROM filmes WHERE LOWER(genero)=?", (termo,))
            resultados = cursor.fetchall()

            if not resultados:
                cursor.execute("SELECT titulo FROM filmes WHERE LOWER(titulo) LIKE ?", (f"%{termo}%",))
                resultados = cursor.fetchall()

            self.label.setText("Resultado da Pesquisa")
            self.label1.setText("")
            self.label2.setText("")
            self.label3.setText("")

            if not resultados:
                self.label1.setText("Nenhum filme encontrado.")
            else:
                labels = [self.label1, self.label2, self.label3]
                for i, filme in enumerate(resultados):
                    if i < len(labels):
                        labels[i].setText(str(filme[0]))

        except mariadb.Error as e:
            QMessageBox.critical(self.MainWindow, "Erro no banco", f"Erro de conexão: {e}")
        except Exception as e:
            print(f"Erro inesperado: {e}")
        finally:
            if conexao:
                conexao.close()

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_Menu(id_cliente=None)
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
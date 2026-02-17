from PyQt5 import QtCore, QtGui, QtWidgets
import mariadb

class Ui_DetalhesWindow(object):
    def __init__(self, id_cliente=None):
        self.id_cliente = id_cliente
        self.id_filme = 3

    def setupUi(self, DetalhesWindow):
        self.DetalhesWindow = DetalhesWindow
        DetalhesWindow.setObjectName("DetalhesWindow")
        DetalhesWindow.resize(1200, 800)
        DetalhesWindow.setMinimumSize(QtCore.QSize(1200, 800))
        self.centralwidget = QtWidgets.QWidget(DetalhesWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.horizontalLayout = QtWidgets.QHBoxLayout(self.centralwidget)
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.label_poster = QtWidgets.QLabel(self.centralwidget)
        self.label_poster.setMinimumSize(QtCore.QSize(300, 450))
        self.label_poster.setText("")
        self.label_poster.setPixmap(QtGui.QPixmap("imagens/avatar.jpeg"))
        self.label_poster.setScaledContents(True)
        self.label_poster.setAlignment(QtCore.Qt.AlignCenter)
        self.label_poster.setObjectName("label_poster")
        self.horizontalLayout.addWidget(self.label_poster)
        self.verticalLayout = QtWidgets.QVBoxLayout()
        self.verticalLayout.setObjectName("verticalLayout")
        self.widget_2 = QtWidgets.QWidget(self.centralwidget)
        self.widget_2.setObjectName("widget_2")
        self.verticalLayout.addWidget(self.widget_2)
        self.label_nome = QtWidgets.QLabel(self.centralwidget)
        self.label_nome.setObjectName("label_nome")
        self.verticalLayout.addWidget(self.label_nome)
        self.widget = QtWidgets.QWidget(self.centralwidget)
        self.widget.setObjectName("widget")
        self.verticalLayout.addWidget(self.widget)
        self.label_classificacao = QtWidgets.QLabel(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Fixed, QtWidgets.QSizePolicy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_classificacao.sizePolicy().hasHeightForWidth())
        self.label_classificacao.setSizePolicy(sizePolicy)
        self.label_classificacao.setStyleSheet("QLabel {\n"
                                               "    border: 2px solid #FFA500;\n"
                                               "    border-radius: 10px;\n"
                                               "    padding-left: 6px;\n"
                                               "    padding-right: 6px;\n"
                                               "    background-color: #FFA500;\n"
                                               "    color: white;\n"
                                               "    font-weight: bold;\n"
                                               "    font-size: 20px;\n"
                                               "}\n"
                                               "")
        self.label_classificacao.setObjectName("label_classificacao")
        self.verticalLayout.addWidget(self.label_classificacao)
        self.label_descricao = QtWidgets.QLabel(self.centralwidget)
        self.label_descricao.setStyleSheet("\n"
                                           "          font-size: 16px;\n"
                                           "         ")
        self.label_descricao.setAlignment(QtCore.Qt.AlignJustify | QtCore.Qt.AlignVCenter)
        self.label_descricao.setWordWrap(True)
        self.label_descricao.setObjectName("label_descricao")
        self.verticalLayout.addWidget(self.label_descricao)
        self.label_duracao = QtWidgets.QLabel(self.centralwidget)
        self.label_duracao.setObjectName("label_duracao")
        self.verticalLayout.addWidget(self.label_duracao)
        self.btn_comprar = QtWidgets.QPushButton(self.centralwidget)
        self.btn_comprar.setObjectName("btn_comprar")
        self.verticalLayout.addWidget(self.btn_comprar)
        spacerItem = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.verticalLayout.addItem(spacerItem)
        self.horizontalLayout.addLayout(self.verticalLayout)
        DetalhesWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(DetalhesWindow)
        QtCore.QMetaObject.connectSlotsByName(DetalhesWindow)

        self.btn_comprar.clicked.connect(self.verificar_acesso)

    def retranslateUi(self, DetalhesWindow):
        _translate = QtCore.QCoreApplication.translate
        DetalhesWindow.setWindowTitle(_translate("DetalhesWindow", "Detalhes do Filme"))
        DetalhesWindow.setStyleSheet(_translate("DetalhesWindow", "\n"
                                                                  "    QWidget {\n"
                                                                  "        background-color: #0f172a;\n"
                                                                  "        color: white;\n"
                                                                  "        font-family: Segoe UI;\n"
                                                                  "    }\n"
                                                                  "   "))
        self.label_poster.setStyleSheet(_translate("DetalhesWindow", "\n"
                                                                     "        background-color: #1e293b;\n"
                                                                     "        border-radius: 10px;\n"
                                                                     "        font-size: 18px;\n"
                                                                     "       "))
        self.label_nome.setStyleSheet(_translate("DetalhesWindow", "\n"
                                                                   "          font-size: 22px;\n"
                                                                   "          font-weight: 600;\n"
                                                                   "         "))
        self.label_nome.setText(_translate("DetalhesWindow", "Avatar 3: Fogo e Cinzas"))
        self.label_classificacao.setText(_translate("DetalhesWindow", " 14"))
        self.label_descricao.setText(_translate("DetalhesWindow",
                                                "Avatar: Fogo e Cinzas retorna para Pandora numa nova aventura envolvente com a família Sully. A trama mergulha no coração do bioma volumoso e biodiverso da região vulcânica de Pandora, onde a sobrevivência depende do fogo. Após a devastadora guerra contra a RDA e a perda do seu filho mais velho, Jake Sully (Sam Worthington) e Neytiri (Zoe Saldana) devem enfrentar uma nova ameaça: o Povo das Cinzas, uma nova e agressiva tribo Na'vi, conhecida por sua violência extrema e sede de poder, liderada pelo implacável Varang (Oona Chaplin). O misterioso clã é composto por guerreiros que controlam o fogo e cuja lealdade pode desequilibrar o destino do planeta. Diante de novos esforços humanos de colonização e do recente inimigo, a família de Jake deve lutar por sua sobrevivência e pelo futuro de Pandora, caso queiram as suas vidas normais novamente. Tudo isso vai levar eles aos seus limites emocionais e físicos."))
        self.label_duracao.setStyleSheet(_translate("DetalhesWindow", "font-size: 13px;"))
        self.label_duracao.setText(_translate("DetalhesWindow", "Duração: 190 min"))
        self.btn_comprar.setStyleSheet(_translate("DetalhesWindow", "\n"
                                                                    "          QPushButton {\n"
                                                                    "              background-color: #f97316;\n"
                                                                    "              color: white;\n"
                                                                    "              border-radius: 20px;\n"
                                                                    "              padding: 10px 24px;\n"
                                                                    "              font-size: 15px;\n"
                                                                    "              font-weight: 600;\n"
                                                                    "          }\n"
                                                                    "          QPushButton:hover {\n"
                                                                    "              background-color: #ea580c;\n"
                                                                    "          }\n"
                                                                    "          QPushButton:pressed {\n"
                                                                    "              background-color: #c2410c;\n"
                                                                    "          }\n"
                                                                    "         "))
        self.btn_comprar.setText(_translate("DetalhesWindow", "Comprar Ingresso"))

    def verificar_acesso(self):
        if self.id_cliente is None:
            msg = QtWidgets.QMessageBox(self.DetalhesWindow)
            msg.setWindowTitle("Aviso")
            msg.setText("login necessario")
            msg.setStyleSheet("QMessageBox QLabel { color: white; } QPushButton { background-color: #f97316; color: white; border-radius: 5px; padding: 5px; }")
            msg.exec_()
        else:
            self.registrar_no_banco()
            self.abrir_tela_compras()

    def registrar_no_banco(self):
        try:
            conexao = mariadb.connect(host="localhost", user="root", password="", database="cinema")
            cursor = conexao.cursor()
            sql = "INSERT INTO compras (id_cliente, id_filme) VALUES (?, ?)"
            cursor.execute(sql, (self.id_cliente, self.id_filme))
            conexao.commit()
            conexao.close()
        except Exception as e:
            print(f"Erro ao salvar compra: {e}")

    def abrir_tela_compras(self):
        from compras import Ui_PaginaComprar
        self.tela_compras = QtWidgets.QWidget()
        self.ui_compras = Ui_PaginaComprar(
            id_cliente=self.id_cliente,
            id_filme=self.id_filme,
            nome_filme=self.label_nome.text()
        )
        self.ui_compras.setupUi(self.tela_compras)
        self.tela_compras.show()


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    DetalhesWindow = QtWidgets.QMainWindow()
    ui = Ui_DetalhesWindow(id_cliente=None)
    ui.setupUi(DetalhesWindow)
    DetalhesWindow.show()
    sys.exit(app.exec_())
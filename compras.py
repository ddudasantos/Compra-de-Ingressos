from PyQt5 import QtCore, QtGui, QtWidgets
import mariadb
from PyQt5.QtWidgets import QMessageBox


class Ui_PaginaComprar(object):
    def __init__(self, id_cliente=None, id_filme=None, nome_filme=""):
        self.id_cliente = id_cliente
        self.id_filme = id_filme
        self.nome_filme = nome_filme

    def setupUi(self, PaginaComprar):
        PaginaComprar.setObjectName("PaginaComprar")
        PaginaComprar.resize(1200, 800)
        PaginaComprar.setMinimumSize(QtCore.QSize(1200, 800))

        self.PaginaComprar = PaginaComprar

        self.verticalLayout = QtWidgets.QVBoxLayout(PaginaComprar)
        self.verticalLayout.setContentsMargins(50, 30, 50, 30)
        self.verticalLayout.setObjectName("verticalLayout")
        self.label = QtWidgets.QLabel(PaginaComprar)
        self.label.setText("")
        self.label.setPixmap(QtGui.QPixmap("imagens/Logo_com_texto_e_estrela_vermelha-removebg-preview.png"))
        self.label.setScaledContents(True)
        self.label.setMaximumHeight(150)
        self.label.setObjectName("label")
        self.verticalLayout.addWidget(self.label)
        self.lblTitulo = QtWidgets.QLabel(PaginaComprar)
        self.lblTitulo.setStyleSheet("font-size:22px; font-weight:bold; padding: 20px;")
        self.lblTitulo.setAlignment(QtCore.Qt.AlignCenter)
        self.lblTitulo.setObjectName("lblTitulo")
        self.verticalLayout.addWidget(self.lblTitulo)

        spacerItem1 = QtWidgets.QSpacerItem(20, 20, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Fixed)
        self.verticalLayout.addItem(spacerItem1)
        self.formLayout = QtWidgets.QFormLayout()
        self.formLayout.setHorizontalSpacing(20)
        self.formLayout.setVerticalSpacing(15)
        self.formLayout.setObjectName("formLayout")
        self.labelTipo = QtWidgets.QLabel(PaginaComprar)
        self.labelTipo.setStyleSheet("font-size: 14px; padding: 5px;")
        self.labelTipo.setObjectName("labelTipo")
        self.formLayout.setWidget(0, QtWidgets.QFormLayout.LabelRole, self.labelTipo)

        self.comboTipo = QtWidgets.QComboBox(PaginaComprar)
        self.comboTipo.setObjectName("comboTipo")
        self.comboTipo.addItem("")
        self.comboTipo.addItem("")
        self.formLayout.setWidget(0, QtWidgets.QFormLayout.FieldRole, self.comboTipo)

        self.labelDia = QtWidgets.QLabel(PaginaComprar)
        self.labelDia.setStyleSheet("font-size: 14px; padding: 5px;")
        self.labelDia.setObjectName("labelDia")
        self.formLayout.setWidget(1, QtWidgets.QFormLayout.LabelRole, self.labelDia)

        self.comboDia = QtWidgets.QComboBox(PaginaComprar)
        self.comboDia.setObjectName("comboDia")
        self.comboDia.addItem("")
        self.comboDia.addItem("")
        self.comboDia.addItem("")
        self.formLayout.setWidget(1, QtWidgets.QFormLayout.FieldRole, self.comboDia)

        self.labelPagamento = QtWidgets.QLabel(PaginaComprar)
        self.labelPagamento.setStyleSheet("font-size: 14px; padding: 5px;")
        self.labelPagamento.setObjectName("labelPagamento")
        self.formLayout.setWidget(2, QtWidgets.QFormLayout.LabelRole, self.labelPagamento)

        self.comboPagamento = QtWidgets.QComboBox(PaginaComprar)
        self.comboPagamento.setObjectName("comboPagamento")
        self.comboPagamento.addItem("")
        self.comboPagamento.addItem("")
        self.comboPagamento.addItem("")
        self.comboPagamento.addItem("")
        self.formLayout.setWidget(2, QtWidgets.QFormLayout.FieldRole, self.comboPagamento)

        self.verticalLayout.addLayout(self.formLayout)

        spacerItem = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.verticalLayout.addItem(spacerItem)

        self.btnConfirmar = QtWidgets.QPushButton(PaginaComprar)
        self.btnConfirmar.setStyleSheet("""
            QPushButton {
                background-color: #f97316;
                color: white;
                border-radius: 20px;
                padding: 12px 24px;
                font-size: 15px;
                font-weight: 600;
                margin-top: 10px;
            }
            QPushButton:hover { background-color: #ea580c; }
            QPushButton:pressed { background-color: #c2410c; }
        """)
        self.btnConfirmar.setObjectName("btnConfirmar")
        self.verticalLayout.addWidget(self.btnConfirmar)

        self.pushButton = QtWidgets.QPushButton(PaginaComprar)
        self.pushButton.setStyleSheet("""
            QPushButton {
                background-color: #AA4432;
                color: white;
                border: 2px solid #f97316;
                border-radius: 20px;
                padding: 12px 24px;
                font-size: 15px;
                font-weight: 600;
                margin-top: 5px;
            }
            QPushButton:hover { background-color: #f97316; }
            QPushButton:pressed { background-color: #ea580c; }
        """)
        self.pushButton.setObjectName("pushButton")
        self.verticalLayout.addWidget(self.pushButton)

        self.pushButton.clicked.connect(self.voltar)
        self.btnConfirmar.clicked.connect(self.confirmar_pagamento)

        self.retranslateUi(PaginaComprar)
        QtCore.QMetaObject.connectSlotsByName(PaginaComprar)

    def voltar(self):
        self.PaginaComprar.close()

    def retranslateUi(self, PaginaComprar):
        _translate = QtCore.QCoreApplication.translate
        PaginaComprar.setWindowTitle(_translate("PaginaComprar", "Comprar ingresso"))
        PaginaComprar.setStyleSheet(_translate("PaginaComprar", """
            QWidget { background-color: #0f172a; color: white; font-family: Segoe UI; }
            QComboBox { background-color: #1e293b; border: 1px solid #3a3a5e; border-radius: 8px; padding: 8px; color: white; min-height: 30px; }
            QComboBox:hover { border: 1px solid #f97316; }
            QComboBox QAbstractItemView { background-color: #1e293b; color: white; selection-background-color: #f97316; }
        """))
        self.lblTitulo.setText(_translate("PaginaComprar", "Comprar ingresso"))
        self.labelTipo.setText(_translate("PaginaComprar", "Tipo de ingresso:"))
        self.comboTipo.setItemText(0, _translate("PaginaComprar", "Inteira"))
        self.comboTipo.setItemText(1, _translate("PaginaComprar", "Meia"))
        self.labelDia.setText(_translate("PaginaComprar", "Dia:"))
        self.comboDia.setItemText(0, _translate("PaginaComprar", "10/03"))
        self.comboDia.setItemText(1, _translate("PaginaComprar", "11/03"))
        self.comboDia.setItemText(2, _translate("PaginaComprar", "12/03"))
        self.labelPagamento.setText(_translate("PaginaComprar", "Pagamento:"))
        self.comboPagamento.setItemText(0, _translate("PaginaComprar", "Pix"))
        self.comboPagamento.setItemText(1, _translate("PaginaComprar", "Cartão de crédito"))
        self.comboPagamento.setItemText(2, _translate("PaginaComprar", "Cartão de débito"))
        self.comboPagamento.setItemText(3, _translate("PaginaComprar", "Dinheiro"))
        self.btnConfirmar.setText(_translate("PaginaComprar", "Confirmar Pagamento"))
        self.pushButton.setText(_translate("PaginaComprar", "Voltar"))

    def set_filme(self, id_filme, nome_filme, id_cliente):
        self.id_filme = id_filme
        self.nome_filme = nome_filme
        self.id_cliente = id_cliente
        self.lblTitulo.setText(f"Comprar ingresso: {nome_filme}")

    def confirmar_pagamento(self):

        if self.id_cliente is None:
            msg = QMessageBox(self.PaginaComprar)
            msg.setWindowTitle("Aviso")
            msg.setText("login necessario")
            msg.setStyleSheet(
                "QMessageBox QLabel { color: white; } QPushButton { background-color: #f97316; color: white; border-radius: 5px; padding: 5px; }")
            msg.exec_()
            return

        tipo = self.comboTipo.currentText()
        dia = self.comboDia.currentText()
        pagamento = self.comboPagamento.currentText()
        try:
            conexao = mariadb.connect(host="localhost", user="root", password="", database="cinema")
            cursor = conexao.cursor()
            sql = """
            INSERT INTO compras (id_cliente, id_filme, tipo_ingresso, dia, pagamento)
            VALUES (?, ?, ?, ?, ?)
            """
            cursor.execute(sql, (self.id_cliente, self.id_filme, tipo, dia, pagamento))

            conexao.commit()
            QMessageBox.information(self.PaginaComprar, "Sucesso", f"Compra de '{self.nome_filme}' realizada!")
            self.PaginaComprar.close()

        except mariadb.Error as e:
            QMessageBox.critical(self.PaginaComprar, "Erro no banco", f"Falha ao salvar: {e}")
        finally:
            if 'conexao' in locals() and conexao:
                conexao.close()


if __name__ == "__main__":
    import sys

    app = QtWidgets.QApplication(sys.argv)
    PaginaComprar = QtWidgets.QWidget()
    # Teste: passando id_cliente=None para ver o erro ou um numero para simular login
    ui = Ui_PaginaComprar(id_cliente=None, id_filme=1, nome_filme="Filme Teste")
    ui.setupUi(PaginaComprar)
    PaginaComprar.show()
    sys.exit(app.exec_())
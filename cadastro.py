from PyQt5 import QtCore, QtGui, QtWidgets
import mariadb
from PyQt5.QtWidgets import QMessageBox


class Ui_TelaCadastro(object):
    def setupUi(self, TelaCadastro):
        self.TelaCadastro = TelaCadastro
        TelaCadastro.setObjectName("TelaCadastro")
        TelaCadastro.resize(1200, 800)
        self.hboxlayout = QtWidgets.QHBoxLayout(TelaCadastro)
        self.hboxlayout.setObjectName("hboxlayout")
        self.frameCadastro = QtWidgets.QFrame(TelaCadastro)
        self.frameCadastro.setObjectName("frameCadastro")
        self.vboxlayout = QtWidgets.QVBoxLayout(self.frameCadastro)
        self.vboxlayout.setObjectName("vboxlayout")
        self.label = QtWidgets.QLabel(self.frameCadastro)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Ignored, QtWidgets.QSizePolicy.Ignored)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label.sizePolicy().hasHeightForWidth())
        self.label.setSizePolicy(sizePolicy)
        self.label.setMaximumSize(QtCore.QSize(16777215, 250))
        font = QtGui.QFont()
        font.setFamily("Segoe UI")
        self.label.setFont(font)
        self.label.setText("")
        self.label.setPixmap(QtGui.QPixmap("imagens/Logo_com_texto_e_estrela_vermelha-removebg-preview.png"))
        self.label.setScaledContents(True)
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setObjectName("label")
        self.vboxlayout.addWidget(self.label)
        self.lineEditNome = QtWidgets.QLineEdit(self.frameCadastro)
        self.lineEditNome.setObjectName("lineEditNome")
        self.vboxlayout.addWidget(self.lineEditNome)
        self.lineEditEmail = QtWidgets.QLineEdit(self.frameCadastro)
        self.lineEditEmail.setObjectName("lineEditEmail")
        self.vboxlayout.addWidget(self.lineEditEmail)
        self.lineEdit = QtWidgets.QLineEdit(self.frameCadastro)
        self.lineEdit.setEchoMode(QtWidgets.QLineEdit.Password)
        self.lineEdit.setObjectName("lineEdit")
        self.vboxlayout.addWidget(self.lineEdit)
        self.btnConfirmar = QtWidgets.QPushButton(self.frameCadastro)
        self.btnConfirmar.setStyleSheet(" QPushButton {\n"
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
"         ")
        self.btnConfirmar.setObjectName("btnConfirmar")
        self.vboxlayout.addWidget(self.btnConfirmar)
        self.pushButton = QtWidgets.QPushButton(self.frameCadastro)
        self.pushButton.setStyleSheet(" QPushButton {\n"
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
"         ")
        self.pushButton.setObjectName("pushButton")
        self.vboxlayout.addWidget(self.pushButton)
        self.hboxlayout.addWidget(self.frameCadastro)

        self.retranslateUi(TelaCadastro)
        QtCore.QMetaObject.connectSlotsByName(TelaCadastro)

        # BOTÕES
        self.pushButton.clicked.connect(TelaCadastro.close)
        self.btnConfirmar.clicked.connect(self.cadastrar_usuario)  # ← SÓ ISSO AQUI FOI LIGADO

    def retranslateUi(self, TelaCadastro):
        _translate = QtCore.QCoreApplication.translate
        TelaCadastro.setWindowTitle(_translate("TelaCadastro", "Cinema - Compra"))
        TelaCadastro.setStyleSheet(_translate("TelaCadastro", "\n"
"    QWidget {\n"
"        background-color: #0f0f14;\n"
"        color: white;\n"
"        font-family: Segoe UI;\n"
"    }\n"
"\n"
"    QLineEdit {\n"
"        background-color: #1e1e2e;\n"
"        border-radius: 8px;\n"
"        padding: 8px;\n"
"        border: 1px solid #3a3a5e;\n"
"    }\n"
"\n"
"    QPushButton {\n"
"        background-color: #e50914;\n"
"        border-radius: 10px;\n"
"        padding: 10px;\n"
"        font-weight: bold;\n"
"    }\n"
"\n"
"    QPushButton:hover {\n"
"        background-color: #ff1f2d;\n"
"    }\n"
"   "))
        self.frameCadastro.setStyleSheet(_translate("TelaCadastro", "\n"
"        QFrame {\n"
"            background-color: #161625;\n"
"            border-radius: 15px;\n"
"        }\n"
"      "))
        self.lineEditNome.setPlaceholderText(_translate("TelaCadastro", "Nome completo"))
        self.lineEditEmail.setPlaceholderText(_translate("TelaCadastro", "Email"))
        self.lineEdit.setPlaceholderText(_translate("TelaCadastro", "Senha"))
        self.btnConfirmar.setText(_translate("TelaCadastro", "Confirmar Cadastro"))
        self.pushButton.setText(_translate("TelaCadastro", "Voltar"))

    def cadastrar_usuario(self):
        nome = self.lineEditNome.text().strip()
        email = self.lineEditEmail.text().strip()
        senha = self.lineEdit.text().strip()
        estilo_msg = """
                    QMessageBox {
                        background-color: #0f172a; /* Fundo igual ao das telas */
                        border: 1px solid #334155;
                    }
                    QLabel {
                        color: white;
                        font-size: 14px;
                        font-family: 'Segoe UI';
                    }
                    QPushButton {
                        background-color: #f97316;
                        color: white;
                        border-radius: 8px;
                        padding: 6px 20px;
                        font-weight: bold;
                        min-width: 80px;
                    }
                    QPushButton:hover {
                        background-color: #ea580c;
                    }
                """

        if not nome or not email or not senha:
            msg = QMessageBox(self.TelaCadastro)
            msg.setWindowTitle("Erro")
            msg.setText("Preencha todos os campos.")
            msg.setIcon(QMessageBox.Warning)
            msg.setStyleSheet(estilo_msg)
            msg.exec_()
            return

        conexao = None
        cursor = None

        try:
            conexao = mariadb.connect(
                host="localhost",
                user="root",
                password="",
                database="cinema"
            )

            cursor = conexao.cursor()

            sql = "INSERT INTO clientes (usuario, senha) VALUES (?, ?)"
            cursor.execute(sql, (email, senha))
            conexao.commit()

            msg = QMessageBox(self.TelaCadastro)
            msg.setWindowTitle("Sucesso")
            msg.setText("Usuário cadastrado com sucesso!")
            msg.setIcon(QMessageBox.Information)
            msg.setStyleSheet(estilo_msg)
            msg.exec_()

            self.TelaCadastro.close()

        except mariadb.IntegrityError:
            msg = QMessageBox(self.TelaCadastro)
            msg.setWindowTitle("Erro")
            msg.setText("Usuário já cadastrado!")
            msg.setIcon(QMessageBox.Warning)
            msg.setStyleSheet(estilo_msg)
            msg.exec_()

        except mariadb.Error as e:
            msg = QMessageBox(self.TelaCadastro)
            msg.setWindowTitle("Erro no banco")
            msg.setText(str(e))
            msg.setIcon(QMessageBox.Critical)
            msg.setStyleSheet(estilo_msg)
            msg.exec_()

        finally:
            if cursor:
                cursor.close()
            if conexao:
                conexao.close()


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    TelaCadastro = QtWidgets.QWidget()
    ui = Ui_TelaCadastro()
    ui.setupUi(TelaCadastro)
    TelaCadastro.show()
    sys.exit(app.exec_())

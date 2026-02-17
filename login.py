from PyQt5 import QtCore, QtGui, QtWidgets
import mariadb

class Ui_LoginWindow(object):
    def setupUi(self, LoginWindow):
        self.LoginWindow = LoginWindow
        self.id_cliente = None
        LoginWindow.setObjectName("LoginWindow")
        LoginWindow.resize(1200, 800)
        LoginWindow.setMinimumSize(QtCore.QSize(1200, 800))

        self.centralwidget = QtWidgets.QWidget(LoginWindow)
        self.centralwidget.setObjectName("centralwidget")

        self.verticalLayout = QtWidgets.QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName("verticalLayout")

        self.label_logo = QtWidgets.QLabel(self.centralwidget)
        self.label_logo.setAlignment(QtCore.Qt.AlignCenter)
        self.label_logo.setObjectName("label_logo")
        self.verticalLayout.addWidget(self.label_logo)

        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setText("")
        pixmap = QtGui.QPixmap("imagens/cine-removebg-preview.png")
        if not pixmap.isNull():
            self.label.setPixmap(pixmap)
        self.label.setScaledContents(True)
        self.label.setObjectName("label")
        self.verticalLayout.addWidget(self.label)

        self.input_email = QtWidgets.QLineEdit(self.centralwidget)
        self.input_email.setObjectName("input_email")
        self.verticalLayout.addWidget(self.input_email)

        self.input_senha = QtWidgets.QLineEdit(self.centralwidget)
        self.input_senha.setEchoMode(QtWidgets.QLineEdit.Password)
        self.input_senha.setObjectName("input_senha")
        self.verticalLayout.addWidget(self.input_senha)

        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setStyleSheet("""
            QPushButton {
                background-color: #f97316;
                color: white;
                border-radius: 20px;
                font-size: 14px;
                font-weight: 600;
            }
            QPushButton:hover {
                background-color: #ea580c;
            }
            QPushButton:pressed {
                background-color: #c2410c;
            }
        """)
        self.pushButton.setObjectName("pushButton")
        self.verticalLayout.addWidget(self.pushButton)

        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setStyleSheet(self.pushButton.styleSheet())
        self.pushButton_2.setObjectName("pushButton_2")
        self.verticalLayout.addWidget(self.pushButton_2)

        self.pushButton_3 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_3.setStyleSheet(self.pushButton.styleSheet())
        self.pushButton_3.setObjectName("pushButton_3")
        self.verticalLayout.addWidget(self.pushButton_3)

        LoginWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(LoginWindow)
        QtCore.QMetaObject.connectSlotsByName(LoginWindow)

        self.pushButton.clicked.connect(self.fazer_login)
        self.pushButton_2.clicked.connect(self.abrir_tela_cadastro)
        self.pushButton_3.clicked.connect(self.voltar_para_ingressos)

    def retranslateUi(self, LoginWindow):
        _translate = QtCore.QCoreApplication.translate
        LoginWindow.setWindowTitle(_translate("LoginWindow", "Login - Ingressos"))

        self.label_logo.setStyleSheet("""
            font-size: 22px;
            font-weight: 600;
        """)
        self.label_logo.setText(_translate("LoginWindow", "🎟 Ingressos Online"))

        self.input_email.setStyleSheet("""
            QLineEdit {
                border: 1px solid #d1d5db;
                border-radius: 8px;
                padding: 6px 10px;
                font-size: 13px;
            }
            QLineEdit:focus {
                border: 1px solid #f97316;
            }
        """)
        self.input_email.setPlaceholderText(_translate("LoginWindow", "Email ou Usuário"))

        self.input_senha.setStyleSheet(self.input_email.styleSheet())
        self.input_senha.setPlaceholderText(_translate("LoginWindow", "Senha"))

        self.pushButton.setText(_translate("LoginWindow", "Entrar"))
        self.pushButton_2.setText(_translate("LoginWindow", "Fazer Cadastro"))
        self.pushButton_3.setText(_translate("LoginWindow", "Voltar"))

    def fazer_login(self):
        usuario = self.input_email.text().strip()
        senha = self.input_senha.text().strip()

        # Estilo para as caixas de mensagem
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

        if not usuario or not senha:
            msg = QtWidgets.QMessageBox(self.LoginWindow)
            msg.setWindowTitle("Aviso")
            msg.setText("Preencha todos os campos!")
            msg.setIcon(QtWidgets.QMessageBox.Warning)
            msg.setStyleSheet(estilo_msg)
            msg.exec_()
            return
        try:
            conexao = mariadb.connect(
                host="localhost",
                user="root",
                password="",
                database="cinema"
            )
            cursor = conexao.cursor()
            sql = "SELECT id_cliente FROM clientes WHERE usuario = ? AND senha = ?"
            cursor.execute(sql, (usuario, senha))
            resultado = cursor.fetchone()
            cursor.close()
            conexao.close()

            if resultado:
                self.id_cliente = resultado[0]
                msg = QtWidgets.QMessageBox(self.LoginWindow)
                msg.setWindowTitle("Sucesso")
                msg.setText("Login realizado com sucesso!")
                msg.setIcon(QtWidgets.QMessageBox.Information)
                msg.setStyleSheet(estilo_msg)
                msg.exec_()
                self.abrir_ingressos()
            else:
                msg = QtWidgets.QMessageBox(self.LoginWindow)
                msg.setWindowTitle("Erro")
                msg.setText("Usuário ou senha inválidos!")
                msg.setIcon(QtWidgets.QMessageBox.Critical)
                msg.setStyleSheet(estilo_msg)
                msg.exec_()

        except mariadb.Error as erro:
            msg = QtWidgets.QMessageBox(self.LoginWindow)
            msg.setWindowTitle("Erro Crítico")
            msg.setText(f"Erro ao conectar ao banco:\n{erro}")
            msg.setIcon(QtWidgets.QMessageBox.Critical)
            msg.setStyleSheet(estilo_msg)
            msg.exec_()

    def abrir_ingressos(self):
        from ingressos import Ui_Menu

        self.ingressos_window = QtWidgets.QMainWindow()
        self.ui_ingressos = Ui_Menu(self.id_cliente)
        self.ui_ingressos.setupUi(self.ingressos_window)
        self.ingressos_window.show()
        self.LoginWindow.close()

    def abrir_tela_cadastro(self):
        from cadastro import Ui_TelaCadastro
        self.cadastro = QtWidgets.QWidget()
        self.ui_cadastro = Ui_TelaCadastro()
        self.ui_cadastro.setupUi(self.cadastro)
        self.cadastro.show()

    def voltar_para_ingressos(self):
        from ingressos import Ui_Menu

        self.ingressos_window = QtWidgets.QMainWindow()

        id_cliente = getattr(self, "id_cliente", None)
        self.ui_ingressos = Ui_Menu(id_cliente)
        self.ui_ingressos.setupUi(self.ingressos_window)
        self.ingressos_window.show()
        self.LoginWindow.close()

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    LoginWindow = QtWidgets.QMainWindow()
    ui = Ui_LoginWindow()
    ui.setupUi(LoginWindow)
    LoginWindow.show()
    sys.exit(app.exec_())
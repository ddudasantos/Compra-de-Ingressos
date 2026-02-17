from PyQt5.QtWidgets import QApplication, QLabel
import sys

app = QApplication(sys.argv)
label = QLabel("PyQt5 funcionando!")
label.show()
sys.exit(app.exec_())

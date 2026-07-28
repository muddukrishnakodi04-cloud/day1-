from PyQt5 import QtWidgets, uic
import sys
import os


class MyWindow(QtWidgets.QMainWindow):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Load the UI Page
        ui_path = os.path.dirname(os.path.abspath(__file__))
        uic.loadUi(os.path.join(ui_path, "main.ui"), self)

        self.Login_button.clicked.connect(self.Verify_user)

    def Verify_user(self):
        print("Button clicked!")
        username = self.username_lineEdit.text()
        password = self.password_lineEdit.text()

        if username == "Sai" and password == "1234":
            self.label_3.setText("User is correct!")
        else:
            self.label_3.setText("Invalid User")

        print(username, password)
        
        


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    main = MyWindow()
    main.show()
    sys.exit(app.exec_())

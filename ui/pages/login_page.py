from pathlib import Path

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QWidget, QLineEdit, QInputDialog, QMessageBox

from ui.generated.ui_login_page import Ui_loginPage
from vault import Vault

RESOURCES_DIR = Path(__file__).resolve().parent.parent / "resources"


class LoginPage(QWidget):
    unlocked = Signal()

    def __init__(self, vault: Vault):
        super().__init__()
        self.ui = Ui_loginPage()
        self.ui.setupUi(self)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.ui.lockIconLabel.setPixmap(QPixmap(str(RESOURCES_DIR / "lock.png")))

        self.vault = vault
        self.first_password = None

        if not self.vault.exists():
            self.ui.titleLabel.setText("Create password")
            self.ui.unlockButton.setText("Create")

        self.ui.unlockButton.clicked.connect(self.submit)
        self.ui.passwordEdit.returnPressed.connect(self.submit)
        self.ui.showButton.toggled.connect(self.toggle_password)

    def toggle_password(self, checked: bool):
        mode = QLineEdit.EchoMode.Normal if checked else QLineEdit.EchoMode.Password
        self.ui.passwordEdit.setEchoMode(mode)
        self.ui.showButton.setText("Hide" if checked else "Show")

    def submit(self):
        password = self.ui.passwordEdit.text()
        if not password:
            return
        self.ui.passwordEdit.clear()

        if self.vault.exists():
            if self.vault.unlock(password):
                self.unlocked.emit()
            else:
                self.ui.hintLabel.setText("Wrong password")
        elif self.first_password is None:
            self.first_password = password
            self.ui.hintLabel.setText("Type the same password again")
        elif password == self.first_password:
            self.first_password = None
            self.vault.create(password)
            self.unlocked.emit()
        else:
            self.first_password = None
            self.ui.hintLabel.setText("Passwords do not match. Start again")

from pathlib import Path

from PySide6.QtWidgets import QStackedWidget, QMainWindow

from ui.pages.login_page import LoginPage
from ui.pages.vault_page import VaultPage
from vault import Vault

VAULT_PATH = Path(__file__).resolve().parent / "lockbox"


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Password Manager")
        self.resize(1000, 600)

        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)

        self.login_page = LoginPage(Vault(VAULT_PATH))
        self.vault_page = VaultPage()

        self.stack.addWidget(self.login_page)
        self.stack.addWidget(self.vault_page)
        self.stack.setCurrentWidget(self.login_page)

        self.login_page.unlocked.connect(self.show_vault)

    def show_vault(self):
        self.stack.setCurrentWidget(self.vault_page)

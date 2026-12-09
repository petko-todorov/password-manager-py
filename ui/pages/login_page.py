from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QWidget

from ui.generated.ui_login_page import Ui_loginPage

RESOURCES_DIR = Path(__file__).resolve().parent.parent / "resources"


class LoginPage(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_loginPage()
        self.ui.setupUi(self)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        self.ui.lockIconLabel.setPixmap(QPixmap(str(RESOURCES_DIR / "lock.png")))

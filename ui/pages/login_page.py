import json
import math
import time
import ctypes
import sys

from pathlib import Path

from PySide6.QtCore import (
    QAbstractAnimation, QPoint, QPropertyAnimation, Qt, QTimer, Signal
)
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QLineEdit, QWidget

from ui.generated.ui_login_page import Ui_loginPage
from vault import Vault

RESOURCES_DIR = Path(__file__).resolve().parent.parent / "resources"
STATE_FILE = Path(__file__).resolve().parents[2] / ".lockbox.state"
MAX_ATTEMPTS = 3
LOCK_SECONDS = 10 * 60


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
        self.default_hint = self.ui.hintLabel.text()

        self.lock_timer = QTimer(self)
        self.lock_timer.setInterval(1000)
        self.lock_timer.timeout.connect(self.update_lock)

        self.shake_animation = QPropertyAnimation(self.ui.passwordEdit, b"pos", self)
        self.shake_animation.setDuration(400)

        if not self.vault.exists():
            self.ui.titleLabel.setText("Create password")
            self.ui.unlockButton.setText("Create")

        self.ui.unlockButton.clicked.connect(self.submit)
        self.ui.passwordEdit.returnPressed.connect(self.submit)
        self.ui.showButton.toggled.connect(self.toggle_password)

        self.update_lock()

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
                STATE_FILE.unlink(missing_ok=True)
                self.ui.hintLabel.setText(self.default_hint)
                self.unlocked.emit()
            else:
                self.register_failure()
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
            self.shake()

    @staticmethod
    def read_state() -> dict:
        try:
            return json.loads(STATE_FILE.read_text())
        except (FileNotFoundError, ValueError):
            return {}

    def register_failure(self):
        state = self.read_state()
        state["failed_attempts"] = state.get("failed_attempts", 0) + 1
        self.shake()

        left = MAX_ATTEMPTS - state["failed_attempts"]
        if left <= 0:
            state["locked_until"] = time.time() + LOCK_SECONDS
        self.write_state(state)

        if left <= 0:
            self.update_lock()
        else:
            self.ui.hintLabel.setText(f"Wrong password. Attempts left: {left}")

    @staticmethod
    def write_state(state: dict):
        STATE_FILE.unlink(missing_ok=True)
        STATE_FILE.write_text(json.dumps(state))
        if sys.platform == "win32":
            hidden = 0x02
            ctypes.windll.kernel32.SetFileAttributesW(str(STATE_FILE), hidden)

    def update_lock(self):
        locked_until = self.read_state().get("locked_until", 0)
        if not locked_until:
            if self.lock_timer.isActive():
                self.clear_lock()
            return

        remaining = math.ceil(locked_until - time.time())
        if remaining <= 0:
            self.clear_lock()
            return

        self.ui.passwordEdit.setEnabled(False)
        self.ui.unlockButton.setEnabled(False)
        minutes, seconds = divmod(remaining, 60)
        self.ui.hintLabel.setText(
            f"Too many attempts. Try again in {minutes:02}:{seconds:02}"
        )
        self.lock_timer.start()

    def clear_lock(self):
        self.lock_timer.stop()
        STATE_FILE.unlink(missing_ok=True)
        self.ui.passwordEdit.setEnabled(True)
        self.ui.unlockButton.setEnabled(True)
        self.ui.hintLabel.setText(self.default_hint)
        self.ui.passwordEdit.setFocus()

    def shake(self):
        if self.shake_animation.state() == QAbstractAnimation.State.Running:
            return

        start = self.ui.passwordEdit.pos()
        offsets = [0, -10, 10, -8, 8, -4, 4, 0]
        for i, offset in enumerate(offsets):
            step = i / (len(offsets) - 1)
            self.shake_animation.setKeyValueAt(step, start + QPoint(offset, 0))
        self.shake_animation.start()

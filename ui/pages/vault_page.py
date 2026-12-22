from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtWidgets import (
    QApplication, QWidget, QHBoxLayout, QPushButton,
    QTableWidgetItem, QHeaderView, QAbstractItemView,
)

from ui.generated.ui_vault_page import Ui_vaultPage

CLIPBOARD_CLEAR_MS = 30_000


class VaultPage(QWidget):
    lock_requested = Signal()

    def __init__(self):
        super().__init__()
        self.ui = Ui_vaultPage()
        self.ui.setupUi(self)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)  # paint the page background

        self.entries = []

        table = self.ui.table
        table.setHorizontalHeaderLabels(["Site / app", "Username", "Password", "Actions"])
        table.verticalHeader().setVisible(False)
        table.verticalHeader().setDefaultSectionSize(64)
        table.setShowGrid(False)
        table.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        table.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        table.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        table.setVerticalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)

        header = table.horizontalHeader()
        header.setStretchLastSection(False)
        header.setDefaultAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)

        for col in range(4):
            header.setSectionResizeMode(col, QHeaderView.ResizeMode.Stretch)

        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.Fixed)

        header.model().setHeaderData(
            3, Qt.Orientation.Horizontal,
            Qt.AlignmentFlag.AlignCenter,
            Qt.ItemDataRole.TextAlignmentRole
        )

        table.setColumnWidth(2, 140)
        table.setColumnWidth(3, 250)

        self.ui.lockButton.clicked.connect(self.lock_requested.emit)
        self.ui.searchEdit.textChanged.connect(self.filter_rows)

    def set_entries(self, entries):
        self.entries = list(entries)
        table = self.ui.table
        table.setRowCount(len(self.entries))

        for row, entry in enumerate(self.entries):
            site_item = QTableWidgetItem(entry["site"])
            font = site_item.font()
            font.setBold(True)
            site_item.setFont(font)

            table.setItem(row, 0, site_item)
            table.setItem(row, 1, QTableWidgetItem(entry["user"]))
            table.setItem(row, 2, QTableWidgetItem("••••••••"))  # never show the real password
            table.setCellWidget(row, 3, self._make_actions_cell(entry))

        if hasattr(self.ui, "countLabel"):
            self.ui.countLabel.setText(f"{len(self.entries)} entries")

    def _make_actions_cell(self, entry):
        cell = QWidget()
        cell.setObjectName("actionsCell")
        cell.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        copy_button = QPushButton("Copy")
        copy_button.setObjectName("rowButton")
        copy_button.setCursor(Qt.CursorShape.PointingHandCursor)
        copy_button.clicked.connect(lambda: self.copy_password(entry["password"]))

        edit_button = QPushButton("Edit")
        edit_button.setObjectName("rowButton")
        edit_button.setCursor(Qt.CursorShape.PointingHandCursor)

        layout = QHBoxLayout(cell)
        layout.setContentsMargins(16, 0, 16, 0)
        layout.setSpacing(8)
        layout.addWidget(copy_button)
        layout.addWidget(edit_button)
        return cell

    @staticmethod
    def copy_password(password):
        clipboard = QApplication.clipboard()
        clipboard.setText(password)
        QTimer.singleShot(
            CLIPBOARD_CLEAR_MS,
            lambda: clipboard.clear() if clipboard.text() == password else None,
        )

    def filter_rows(self, text):
        text = text.strip().lower()
        for row, entry in enumerate(self.entries):
            match = text in entry["site"].lower() or text in entry["user"].lower()
            self.ui.table.setRowHidden(row, not match)

    def clear(self):
        self.ui.searchEdit.clear()
        self.ui.table.setRowCount(0)
        self.entries = []

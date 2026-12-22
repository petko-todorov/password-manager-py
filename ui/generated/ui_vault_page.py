# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'vault_pageDElixD.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout,
    QHeaderView, QLabel, QLayout, QLineEdit,
    QPushButton, QSizePolicy, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)

class Ui_vaultPage(object):
    def setupUi(self, vaultPage):
        if not vaultPage.objectName():
            vaultPage.setObjectName(u"vaultPage")
        vaultPage.resize(1000, 600)
        vaultPage.setStyleSheet(u"QWidget#vaultPage { background-color: #15181e; }\n"
"\n"
"QFrame#card {\n"
"    background: transparent;\n"
"    border: none;\n"
"}\n"
"\n"
"QLabel { background: transparent; color: #e8eaf0; font-family: \"Noto Sans\", \"Open Sans\"; }\n"
"QLabel#titleLabel { font-size: 24pt; font-weight: bold; }\n"
"QLabel#countLabel, QLabel#autoLockLabel { color: #9aa0ad; }\n"
"\n"
"QLineEdit#searchEdit {\n"
"    background-color: #1e222b;\n"
"    border: 1px solid #2a2f3a;\n"
"    border-radius: 8px;\n"
"    padding: 0 12px;\n"
"    min-height: 44px;\n"
"    color: #e8eaf0;\n"
"}\n"
"QLineEdit#searchEdit:focus { border: 1px solid #7aa7ff; }\n"
"\n"
"QPushButton#addButton {\n"
"    background-color: #7aa7ff;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    color: #10131a;\n"
"    font-weight: bold;\n"
"    padding: 0 20px;\n"
"    min-height: 44px;\n"
"	max-width: 100px;\n"
"}\n"
"QPushButton#addButton:hover { background-color: #92b8ff; }\n"
"QPushButton#addButton:pressed { background-color: #6693e6; }\n"
"\n"
"QPu"
                        "shButton#lockButton, QPushButton#rowButton {\n"
"    background-color: #272c37;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    color: #e8eaf0;\n"
"    padding: 0 16px;\n"
"    min-height: 44px;\n"
"	max-width: 100px;\n"
"}\n"
"QPushButton#lockButton:hover, QPushButton#rowButton:hover { background-color: #303644; }\n"
"QPushButton#rowButton { min-height: 40px; }\n"
"\n"
"QTableWidget#table {\n"
"    background: transparent;\n"
"    border: none;\n"
"    color: #e8eaf0;\n"
"    font-family: \"Noto Sans\", \"Open Sans\";\n"
"    outline: none;\n"
"}\n"
"QTableWidget#table::item {\n"
"    border-bottom: 1px solid #2a2f3a;\n"
"    padding: 0 16px;\n"
"}\n"
"\n"
"QHeaderView { background: transparent; }\n"
"QHeaderView::section {\n"
"    background: transparent;\n"
"    color: #9aa0ad;\n"
"    border: none;\n"
"    border-bottom: 1px solid #2a2f3a;\n"
"    padding: 12px 16px;\n"
"    font-family: \"Noto Sans\", \"Open Sans\";\n"
"}\n"
"QTableCornerButton::section { background: transparent; border: none; }"
                        "\n"
"\n"
"QWidget#actionsCell { background: transparent; border-bottom: 1px solid #2a2f3a; }")
        self.gridLayout = QGridLayout(vaultPage)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(5, 5, 5, 5)
        self.card = QFrame(vaultPage)
        self.card.setObjectName(u"card")
        self.card.setFrameShape(QFrame.Shape.StyledPanel)
        self.card.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout = QVBoxLayout(self.card)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(30, -1, 30, -1)
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setSizeConstraint(QLayout.SizeConstraint.SetDefaultConstraint)
        self.horizontalLayout.setContentsMargins(-1, 20, -1, 20)
        self.titleLabel = QLabel(self.card)
        self.titleLabel.setObjectName(u"titleLabel")
        font = QFont()
        font.setFamilies([u"Noto Sans"])
        font.setPointSize(24)
        font.setBold(True)
        self.titleLabel.setFont(font)
        self.titleLabel.setTextFormat(Qt.TextFormat.MarkdownText)
        self.titleLabel.setScaledContents(False)

        self.horizontalLayout.addWidget(self.titleLabel)

        self.addButton = QPushButton(self.card)
        self.addButton.setObjectName(u"addButton")

        self.horizontalLayout.addWidget(self.addButton)

        self.lockButton = QPushButton(self.card)
        self.lockButton.setObjectName(u"lockButton")

        self.horizontalLayout.addWidget(self.lockButton)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.searchEdit = QLineEdit(self.card)
        self.searchEdit.setObjectName(u"searchEdit")
        font1 = QFont()
        font1.setPointSize(12)
        self.searchEdit.setFont(font1)
        self.searchEdit.setAutoFillBackground(False)
        self.searchEdit.setStyleSheet(u"margin-bottom: 20px")

        self.verticalLayout.addWidget(self.searchEdit)

        self.table = QTableWidget(self.card)
        if (self.table.columnCount() < 4):
            self.table.setColumnCount(4)
        self.table.setObjectName(u"table")
        self.table.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.table.setRowCount(0)
        self.table.setColumnCount(4)
        self.table.horizontalHeader().setCascadingSectionResizes(False)
        self.table.horizontalHeader().setHighlightSections(True)
        self.table.horizontalHeader().setProperty(u"showSortIndicator", False)
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.verticalHeader().setVisible(True)
        self.table.verticalHeader().setHighlightSections(True)

        self.verticalLayout.addWidget(self.table)


        self.gridLayout.addWidget(self.card, 0, 0, 1, 1)


        self.retranslateUi(vaultPage)

        QMetaObject.connectSlotsByName(vaultPage)
    # setupUi

    def retranslateUi(self, vaultPage):
        vaultPage.setWindowTitle(QCoreApplication.translate("vaultPage", u"Form", None))
        self.titleLabel.setText(QCoreApplication.translate("vaultPage", u"My passwords", None))
        self.addButton.setText(QCoreApplication.translate("vaultPage", u"+ Add", None))
        self.lockButton.setText(QCoreApplication.translate("vaultPage", u"Lock", None))
        self.searchEdit.setText("")
        self.searchEdit.setPlaceholderText(QCoreApplication.translate("vaultPage", u"Search", None))
#if QT_CONFIG(accessibility)
        self.table.setAccessibleName("")
#endif // QT_CONFIG(accessibility)
    # retranslateUi


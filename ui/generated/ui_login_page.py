# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'login_pageklKYrI.ui'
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
    QLabel, QLayout, QLineEdit, QPushButton,
    QSizePolicy, QWidget)

class Ui_loginPage(object):
    def setupUi(self, loginPage):
        if not loginPage.objectName():
            loginPage.setObjectName(u"loginPage")
        loginPage.resize(1000, 600)
        loginPage.setStyleSheet(u"QWidget#loginPage { background-color: #15181E; }\n"
"\n"
"QFrame#card {\n"
"    background-color: #1e222b;\n"
"    border: 1px solid #2a2f3a;\n"
"    border-radius: 14px;\n"
"}\n"
"\n"
"QLabel { background: transparent; color: #e8eaf0; font-family: \"Noto Sans\", \"Open Sans\"; }\n"
"QLabel#titleLabel { font-size: 40pt; font-weight: bold; }\n"
"QLabel#passwordLabel, QLabel#hintLabel { color: #9aa0ad; }\n"
"\n"
"QLineEdit#passwordEdit {\n"
"    background-color: #12151c;\n"
"    border: 1px solid #2a2f3a;\n"
"    border-radius: 8px;\n"
"    padding: 0 12px;\n"
"    color: #e8eaf0;\n"
"}\n"
"QLineEdit#passwordEdit:focus { border: 1px solid #7aa7ff; }\n"
"\n"
"QPushButton#showButton {\n"
"    background-color: #272c37;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    padding: 0 16px;\n"
"    min-height: 44px;\n"
"    color: #e8eaf0;\n"
"	min-width: 100px;\n"
"}\n"
"QPushButton#showButton:hover { background-color: #303644; }\n"
"\n"
"QPushButton#unlockButton {\n"
"    background-color: #7aa7ff;\n"
"    bo"
                        "rder: none;\n"
"    border-radius: 8px;\n"
"    color: #10131a;\n"
"    font-weight: bold;\n"
"    font-size: 11pt;\n"
"}\n"
"QPushButton#unlockButton:hover { background-color: #92b8ff; }\n"
"QPushButton#unlockButton:pressed { background-color: #6693e6; }")
        self.gridLayout = QGridLayout(loginPage)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(100, 50, 100, 50)
        self.card = QFrame(loginPage)
        self.card.setObjectName(u"card")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.card.sizePolicy().hasHeightForWidth())
        self.card.setSizePolicy(sizePolicy)
        self.card.setAutoFillBackground(False)
        self.card.setStyleSheet(u"")
        self.card.setFrameShape(QFrame.Shape.NoFrame)
        self.card.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_2 = QGridLayout(self.card)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.gridLayout_2.setContentsMargins(50, 30, 50, 30)
        self.titleLabel = QLabel(self.card)
        self.titleLabel.setObjectName(u"titleLabel")
        font = QFont()
        font.setFamilies([u"Noto Sans"])
        font.setPointSize(40)
        font.setBold(True)
        self.titleLabel.setFont(font)
        self.titleLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout_2.addWidget(self.titleLabel, 2, 0, 1, 1)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setSpacing(10)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setSizeConstraint(QLayout.SizeConstraint.SetDefaultConstraint)
        self.passwordEdit = QLineEdit(self.card)
        self.passwordEdit.setObjectName(u"passwordEdit")
        self.passwordEdit.setMinimumSize(QSize(0, 44))
        self.passwordEdit.setEchoMode(QLineEdit.EchoMode.Password)
        self.passwordEdit.setClearButtonEnabled(True)

        self.horizontalLayout.addWidget(self.passwordEdit)

        self.showButton = QPushButton(self.card)
        self.showButton.setObjectName(u"showButton")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.showButton.sizePolicy().hasHeightForWidth())
        self.showButton.setSizePolicy(sizePolicy1)
        self.showButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.showButton.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.showButton.setCheckable(True)

        self.horizontalLayout.addWidget(self.showButton)


        self.gridLayout_2.addLayout(self.horizontalLayout, 5, 0, 1, 1)

        self.hintLabel = QLabel(self.card)
        self.hintLabel.setObjectName(u"hintLabel")
        font1 = QFont()
        font1.setFamilies([u"Noto Sans"])
        font1.setPointSize(10)
        self.hintLabel.setFont(font1)
        self.hintLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.hintLabel.setWordWrap(True)

        self.gridLayout_2.addWidget(self.hintLabel, 7, 0, 1, 1)

        self.passwordLabel = QLabel(self.card)
        self.passwordLabel.setObjectName(u"passwordLabel")
        font2 = QFont()
        font2.setFamilies([u"Noto Sans"])
        font2.setPointSize(11)
        self.passwordLabel.setFont(font2)
        self.passwordLabel.setAlignment(Qt.AlignmentFlag.AlignBottom|Qt.AlignmentFlag.AlignLeft)
        self.passwordLabel.setWordWrap(True)

        self.gridLayout_2.addWidget(self.passwordLabel, 4, 0, 1, 1)

        self.unlockButton = QPushButton(self.card)
        self.unlockButton.setObjectName(u"unlockButton")
        self.unlockButton.setMinimumSize(QSize(0, 48))
        self.unlockButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.gridLayout_2.addWidget(self.unlockButton, 6, 0, 1, 1)

        self.lockIconLabel = QLabel(self.card)
        self.lockIconLabel.setObjectName(u"lockIconLabel")
        self.lockIconLabel.setEnabled(True)
        self.lockIconLabel.setMinimumSize(QSize(0, 0))
        self.lockIconLabel.setPixmap(QPixmap(u"../resources/lock.png"))
        self.lockIconLabel.setScaledContents(False)
        self.lockIconLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout_2.addWidget(self.lockIconLabel, 1, 0, 1, 1)


        self.gridLayout.addWidget(self.card, 0, 1, 1, 1)

#if QT_CONFIG(shortcut)
        self.passwordLabel.setBuddy(self.passwordEdit)
#endif // QT_CONFIG(shortcut)

        self.retranslateUi(loginPage)

        self.unlockButton.setDefault(True)


        QMetaObject.connectSlotsByName(loginPage)
    # setupUi

    def retranslateUi(self, loginPage):
        loginPage.setWindowTitle(QCoreApplication.translate("loginPage", u"Form", None))
        self.titleLabel.setText(QCoreApplication.translate("loginPage", u"Vault is locked", None))
        self.passwordEdit.setPlaceholderText(QCoreApplication.translate("loginPage", u"Enter password", None))
        self.showButton.setText(QCoreApplication.translate("loginPage", u"Show", None))
        self.hintLabel.setText(QCoreApplication.translate("loginPage", u"A forgotten master password cannot be recovered.", None))
        self.passwordLabel.setText(QCoreApplication.translate("loginPage", u"Main password", None))
        self.unlockButton.setText(QCoreApplication.translate("loginPage", u"Unlock", None))
        self.lockIconLabel.setText("")
    # retranslateUi


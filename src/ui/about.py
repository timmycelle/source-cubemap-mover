from shared import *
from info import *

from PySide6.QtWidgets import (
    QDialog,
    QDialogButtonBox,
    QVBoxLayout,
    QHBoxLayout,
    QLabel
)
from PySide6.QtCore import (
    QSize,
    Qt
)


class UIMainAbout(QDialog):
    def __init__(self):
        super().__init__()

        self.setWindowTitle(f"About {project_name}")
        self.setFixedSize(QSize(310, 130))
        self.buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok)
        self.buttons.accepted.connect(self.accept)
        self.buttons.rejected.connect(self.reject)
        self.title = QLabel(
            f"<a href='{project_url}'>{project_name}</a> {project_ver}",
            alignment=Qt.AlignmentFlag.AlignCenter,
            openExternalLinks=True
        )
        self.title.setStyleSheet("font-size: 16px; font-weight: bold;")
        self.desc = QLabel(
            project_desc,
            alignment=Qt.AlignmentFlag.AlignCenter
        )
        self.madeby = QLabel(
            f"by <a href='{author_url}'>{author_name}</a>",
            alignment=Qt.AlignmentFlag.AlignCenter,
            openExternalLinks=True
        )

        self._layoutContent = QVBoxLayout()
        self._layoutContent.addWidget(self.title)
        self._layoutContent.addWidget(self.desc)
        self._layoutContent.addWidget(self.madeby)
        self._layout = QVBoxLayout()
        self._layout.addLayout(self._layoutContent)
        self._layout.addWidget(self.buttons)

        self.setLayout(self._layout)
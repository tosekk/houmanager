from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QMouseEvent
from PySide6.QtWidgets import QLabel, QListWidget, QListWidgetItem, QVBoxLayout, QWidget


class TemplateCard(QWidget):
    clicked = Signal(object)

    def __init__(self, title, description, folders):
        super().__init__()
        self.title = title
        self.folders = folders
        self.is_selected = False

        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        self.title_label = QLabel(title)
        self.desc_label = QLabel(description)
        self.folders_list = QListWidget()
        self.folders_list.setSelectionMode(QListWidget.SelectionMode.NoSelection)
        self.folders_list.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.folders_list.setStyleSheet("background: transparent;")

        for folder in folders:
            item = QListWidgetItem(f"📂 {folder}")
            self.folders_list.addItem(item)

        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.addWidget(self.title_label)
        layout.addWidget(self.desc_label)
        layout.addWidget(self.folders_list)

        self.setLayout(layout)

        self.setFixedSize(280, 180)
        self.update_style()

    def mousePressEvent(self, event: QMouseEvent, /) -> None:
        self.clicked.emit(self)

    def set_selected(self, selected: bool) -> None:
        self.is_selected = selected
        self.update_style()

    def update_style(self):
        self.setStyleSheet(
            """
                TemplateCard {
                    background: #2a2a2a;
                    border: 2px solid #555;
                    border-radius: 10px;
                    padding: 10px;
                }
            """
        )

        if self.is_selected:
            self.setStyleSheet(
                """
                    TemplateCard {
                        background: #ff6b35;
                        border: 2px solid #fff;
                        border-radius: 10px;
                        padding: 10px;
                    }
                """
            )

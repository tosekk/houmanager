import os
import sys

from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QFileDialog,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from config import Config
from gradient_label import GradientLabel
from template_card import TemplateCard


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.config = Config()
        self.project_name = ""
        self.project_dir = ""
        self.selected_template = None

        self.setWindowTitle("Houdini Manager")
        self.setFixedSize(600, 800)

        section_font = QFont("Arial", 18)
        section_font.setWeight(QFont.Weight.Black)
        section_font.setCapitalization(QFont.Capitalization.AllUppercase)

        app_name_font = QFont("Arial", 48)
        app_name_font.setWeight(QFont.Weight.Black)
        app_name_font.setCapitalization(QFont.Capitalization.AllUppercase)

        app_version_font = QFont("Arial")
        app_version_font.setWeight(QFont.Weight.Light)

        app_name_label = GradientLabel("Houdini Manager")
        app_name_label.setFont(app_name_font)
        app_name_label.setFixedHeight(40)

        app_version_label = QLabel("Project initialization system v1.0")
        app_version_label.setFont(app_version_font)
        app_version_label.setFixedHeight(12)

        app_header_layout = QVBoxLayout()
        app_header_layout.setSpacing(2)
        app_header_layout.setContentsMargins(5, 5, 5, 5)
        app_header_layout.addWidget(app_name_label)
        app_header_layout.addWidget(app_version_label)
        app_header_layout.setAlignment(Qt.AlignmentFlag.AlignLeft)

        app_header = QWidget()
        app_header.setLayout(app_header_layout)
        app_header.setFixedHeight(100)

        project_name_label = QLabel("Project Name")
        project_name_label.setFont(section_font)
        project_name_label.setFixedHeight(32)

        project_name_line = QLineEdit()
        project_name_label.setFixedHeight(32)
        project_name_line.setPlaceholderText("Enter project name")
        project_name_line.textChanged.connect(self.set_project_name)
        project_name_line.returnPressed.connect(self.commit_project_name)
        project_name_line.returnPressed.connect(project_name_line.clearFocus)

        project_name_layout = QVBoxLayout()
        project_name_layout.addWidget(project_name_label)
        project_name_layout.addWidget(project_name_line)

        project_name_container = QWidget()
        project_name_container.setLayout(project_name_layout)
        project_name_container.setFixedHeight(80)

        project_dir_label = QLabel("Project Location")
        project_dir_label.setFont(section_font)
        project_dir_label.setFixedHeight(32)

        self.project_dir_line = QLineEdit()
        self.project_dir_line.setFixedHeight(32)
        self.project_dir_line.setPlaceholderText("No directory selected")
        self.project_dir_line.textChanged.connect(self.set_project_dir)
        self.project_dir_line.returnPressed.connect(self.commit_project_dir)
        self.project_dir_line.returnPressed.connect(self.project_dir_line.clearFocus)

        project_dir_button = QPushButton("Open")
        project_dir_button.setFixedSize(QSize(100, 36))
        project_dir_button.clicked.connect(self.select_project_dir)

        project_dir_input_layout = QHBoxLayout()
        project_dir_input_layout.addWidget(self.project_dir_line)
        project_dir_input_layout.addWidget(project_dir_button)

        project_dir_layout = QVBoxLayout()
        project_dir_layout.addWidget(project_dir_label)
        project_dir_layout.addLayout(project_dir_input_layout)

        project_dir_container = QWidget()
        project_dir_container.setLayout(project_dir_layout)
        project_dir_container.setFixedHeight(80)

        template_selection_label = QLabel("Template Selection")
        template_selection_label.setFont(section_font)
        template_selection_label.setFixedHeight(32)

        templates = [
            TemplateCard(
                "VFX Standard",
                "Complete pipeline structure for visual effects work",
                ["geo", "flip", "render", "sim", "tex", "comp"],
            ),
            TemplateCard(
                "Procedural Modeling",
                "Optimized structure for procedural modeling",
                ["geo", "tex", "bake", "export"],
            ),
            TemplateCard(
                "Motion Design",
                "Motion design projects structure",
                ["geo", "anim", "render", "export"],
            ),
            TemplateCard(
                "Minimal",
                "Basic structure for quick prototyping",
                ["geo", "flip", "render"],
            ),
        ]

        template_cards_layout = QGridLayout()
        template_cards_layout.setHorizontalSpacing(20)
        template_cards_layout.setVerticalSpacing(20)
        template_cards_layout.setContentsMargins(0, 0, 0, 0)

        for i, template in enumerate(templates):
            row = i // 2
            col = i % 2
            template_cards_layout.addWidget(template, row, col)
            template.clicked.connect(self.on_template_selected)

        template_layout = QVBoxLayout()
        template_layout.addWidget(template_selection_label)
        template_layout.addLayout(template_cards_layout)

        template_container = QWidget()
        template_container.setLayout(template_layout)

        cancel_button = QPushButton("Cancel")
        cancel_button.setFixedHeight(40)
        cancel_button.clicked.connect(self.cancel_project_creation)

        create_and_launch_button = QPushButton("Create & Launch")
        create_and_launch_button.setFixedHeight(40)
        create_and_launch_button.clicked.connect(self.create_and_launch)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(cancel_button)
        buttons_layout.addWidget(create_and_launch_button)

        buttons_container = QWidget()
        buttons_container.setLayout(buttons_layout)

        main_vert_layout = QVBoxLayout()
        main_vert_layout.setContentsMargins(0, 0, 0, 0)
        main_vert_layout.addWidget(app_header)
        main_vert_layout.addWidget(project_name_container)
        main_vert_layout.addWidget(project_dir_container)
        main_vert_layout.addWidget(template_container)
        main_vert_layout.addWidget(buttons_container)

        main_container = QWidget()
        main_container.setLayout(main_vert_layout)

        self.setCentralWidget(main_container)

    def set_project_name(self, text: str) -> None:
        self.project_name = text
        print(f"Project name: {text}")

    def commit_project_name(self) -> None:
        pass

    def set_project_dir(self, text: str) -> None:
        self.project_dir = text
        print(f"Project dir: {text}")

    def select_project_dir(self) -> None:
        selected_directory = QFileDialog.getExistingDirectory(
            self, "Select Folder", os.path.expanduser("~")
        )

        if selected_directory:
            self.project_dir_line.setText(selected_directory)

    def commit_project_dir(self) -> None:
        pass

    def on_template_selected(self, card: TemplateCard) -> None:
        if self.selected_template:
            self.selected_template.set_selected(False)

        card.set_selected(True)
        self.selected_template = card

    def cancel_project_creation(self) -> None:
        QApplication.instance().quit()

    def create_and_launch(self) -> None:
        pass

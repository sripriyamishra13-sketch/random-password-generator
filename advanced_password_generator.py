import sys
import random
import string
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel,
    QLineEdit, QPushButton, QCheckBox,
    QSlider, QFileDialog, QProgressBar
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QClipboard


# ---------- Password Strength ----------
def calculate_strength(pwd):
    score = 0

    if any(c.islower() for c in pwd):
        score += 1
    if any(c.isupper() for c in pwd):
        score += 1
    if any(c.isdigit() for c in pwd):
        score += 1
    if any(c in string.punctuation for c in pwd):
        score += 1
    if len(pwd) >= 12:
        score += 1

    return score * 20  # convert to percentage


# ---------- Main App ----------
class PasswordApp(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Advanced Password Generator")
        self.setGeometry(200, 200, 400, 350)

        layout = QVBoxLayout()

        # Slider
        self.slider_label = QLabel("Length: 12")
        layout.addWidget(self.slider_label)

        self.slider = QSlider(Qt.Orientation.Horizontal)
        self.slider.setMinimum(4)
        self.slider.setMaximum(32)
        self.slider.setValue(12)
        self.slider.valueChanged.connect(self.update_length)
        layout.addWidget(self.slider)

        # Checkboxes
        self.lower = QCheckBox("Lowercase")
        self.upper = QCheckBox("Uppercase")
        self.digits = QCheckBox("Numbers")
        self.symbols = QCheckBox("Symbols")

        self.lower.setChecked(True)
        self.upper.setChecked(True)
        self.digits.setChecked(True)

        layout.addWidget(self.lower)
        layout.addWidget(self.upper)
        layout.addWidget(self.digits)
        layout.addWidget(self.symbols)

        # Output
        self.output = QLineEdit()
        layout.addWidget(self.output)

        # Strength meter
        self.strength = QProgressBar()
        layout.addWidget(self.strength)

        # Buttons
        gen_btn = QPushButton("Generate")
        gen_btn.clicked.connect(self.generate)
        layout.addWidget(gen_btn)

        copy_btn = QPushButton("Copy")
        copy_btn.clicked.connect(self.copy_pwd)
        layout.addWidget(copy_btn)

        save_btn = QPushButton("Save to File")
        save_btn.clicked.connect(self.save_pwd)
        layout.addWidget(save_btn)

        self.setLayout(layout)

        # Dark Theme
        self.setStyleSheet("""
            QWidget {
                background-color: #121212;
                color: white;
                font-size: 14px;
            }
            QLineEdit {
                background-color: #1e1e1e;
                border: 1px solid gray;
                padding: 5px;
            }
            QPushButton {
                background-color: #333;
                padding: 6px;
            }
            QProgressBar {
                border: 1px solid gray;
                text-align: center;
            }
        """)

    # ---------- Functions ----------
    def update_length(self):
        self.slider_label.setText(f"Length: {self.slider.value()}")

    def generate(self):
        chars = ""

        if self.lower.isChecked():
            chars += string.ascii_lowercase
        if self.upper.isChecked():
            chars += string.ascii_uppercase
        if self.digits.isChecked():
            chars += string.digits
        if self.symbols.isChecked():
            chars += string.punctuation

        if not chars:
            self.output.setText("Select options!")
            return

        length = self.slider.value()

        pwd = ''.join(random.choice(chars) for _ in range(length))
        self.output.setText(pwd)

        strength_val = calculate_strength(pwd)
        self.strength.setValue(strength_val)

    def copy_pwd(self):
        QApplication.clipboard().setText(self.output.text())

    def save_pwd(self):
        file, _ = QFileDialog.getSaveFileName(self, "Save File", "", "Text Files (*.txt)")
        if file:
            with open(file, "a") as f:
                f.write(self.output.text() + "\n")


# ---------- Run ----------
app = QApplication(sys.argv)
window = PasswordApp()
window.show()
sys.exit(app.exec())
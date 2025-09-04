import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QPushButton
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

class HelloWorldWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
    
    def initUI(self):
        # Create layout
        layout = QVBoxLayout()
        
        # Create and configure the Hello World label
        self.label = QLabel('Hello World!', self)
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setFont(QFont('Arial', 24, QFont.Bold))
        self.label.setStyleSheet("QLabel { color: #2E86AB; margin: 20px; }")
        
        # Create a button to change the message
        self.button = QPushButton('Click me!', self)
        self.button.setFont(QFont('Arial', 12))
        self.button.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)
        self.button.clicked.connect(self.on_button_click)
        
        # Add widgets to layout
        layout.addWidget(self.label)
        layout.addWidget(self.button)
        
        # Set the layout
        self.setLayout(layout)
        
        # Configure window
        self.setWindowTitle('PyQt Hello World Widget')
        self.setGeometry(300, 300, 400, 200)
        self.setStyleSheet("QWidget { background-color: #F8F9FA; }")
    
    def on_button_click(self):
        if self.label.text() == 'Hello World!':
            self.label.setText('Hello PyQt!')
            self.button.setText('Say Hello World')
        else:
            self.label.setText('Hello World!')
            self.button.setText('Click me!')

def main():
    app = QApplication(sys.argv)
    widget = HelloWorldWidget()
    widget.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()
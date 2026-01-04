import sys
import socket
import threading
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QTextEdit,
    QLineEdit, QPushButton, QLabel, QHBoxLayout
)
from PySide6.QtCore import Qt

HOST = "127.0.0.1"
PORT = 5555

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

class ChatClient(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PySide6 Chat App")
        self.setGeometry(100, 100, 600, 500)
        self.username = None
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        self.username_label = QLabel("Enter username:")
        layout.addWidget(self.username_label)
        self.username_input = QLineEdit()
        layout.addWidget(self.username_input)

        self.connect_btn = QPushButton("Connect")
        self.connect_btn.clicked.connect(self.connect_server)
        layout.addWidget(self.connect_btn)

        self.chat_area = QTextEdit()
        self.chat_area.setReadOnly(True)
        layout.addWidget(self.chat_area)

        msg_layout = QHBoxLayout()
        self.msg_input = QLineEdit()
        self.msg_input.setPlaceholderText("Type your message here...")
        msg_layout.addWidget(self.msg_input)

        self.send_btn = QPushButton("Send")
        self.send_btn.clicked.connect(self.send_message)
        msg_layout.addWidget(self.send_btn)

        layout.addLayout(msg_layout)

        emoji_layout = QHBoxLayout()
        emojis = ["😃", "😂", "❤️", "🔥", "👍", "✨", "😎"]
        for e in emojis:
            btn = QPushButton(e)
            btn.setFixedWidth(40)
            btn.clicked.connect(lambda _, em=e: self.add_emoji(em))
            emoji_layout.addWidget(btn)

        layout.addLayout(emoji_layout)

        self.setLayout(layout)

    def connect_server(self):
        username = self.username_input.text().strip()
        if not username:
            self.chat_area.append("Enter a username first!")
            return

        self.username = username
        try:
            client.connect((HOST, PORT))
            client.send(username.encode())
            self.chat_area.append("Connected to server!")

            threading.Thread(target=self.receive_messages, daemon=True).start()
            self.connect_btn.setEnabled(False)
            self.username_input.setEnabled(False)

        except:
            self.chat_area.append("Connection failed. Server may be offline.")

    def send_message(self):
        msg = self.msg_input.text().strip()
        if msg:
            full_msg = f"{self.username}: {msg}"
            try:
                client.send(full_msg.encode())
                self.chat_area.append(full_msg)
            except:
                self.chat_area.append("Failed to send message.")
            self.msg_input.clear()

    def add_emoji(self, emoji):
        self.msg_input.setText(self.msg_input.text() + emoji)

    def receive_messages(self):
        while True:
            try:
                msg = client.recv(1024).decode()
                self.chat_area.append(msg)
            except:
                self.chat_area.append("Disconnected from server.")
                break

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ChatClient()
    window.show()
    sys.exit(app.exec())

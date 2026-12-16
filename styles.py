"""Tema escuro global do SignDocs (Qt Style Sheets)."""
APP_STYLESHEET = """
QMainWindow, QWidget { background: #111318; color: #e7eaf0; }
QMenuBar, QMenu { background: #191c23; color: #e7eaf0; border: 1px solid #2b303b; }
QMenuBar::item { padding: 7px 12px; background: transparent; }
QMenuBar::item:selected, QMenu::item:selected { background: #293247; color: #ffffff; }
QMenu::item { padding: 7px 24px; }
QPushButton { background: #536dfe; color: #fff; border: 0; padding: 8px 14px; border-radius: 7px; font-weight: 600; }
QPushButton:hover { background: #6b80ff; }
QPushButton:pressed { background: #4056dc; }
QPushButton:disabled { background: #343945; color: #858b98; }
QLineEdit, QSpinBox, QTextEdit, QPlainTextEdit, QComboBox {
 background: #1b1f27; color: #edf0f6; border: 1px solid #353c49;
 border-radius: 6px; padding: 7px; selection-background-color: #536dfe;
}
QListWidget { background: #171a21; border: 1px solid #282e39; outline: 0; }
QListWidget::item { padding: 7px; border-radius: 6px; }
QListWidget::item:selected { background: #293247; color: #fff; }
QScrollArea { background: #171a21; border: 1px solid #282e39; }
QStatusBar { background: #191c23; color: #aeb6c5; border-top: 1px solid #2b303b; }
QLabel { color: #e7eaf0; }
QToolTip { background: #252b36; color: #fff; border: 1px solid #536dfe; }
QDialog { background: #151820; }
"""

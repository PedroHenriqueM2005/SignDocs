"""Diálogo para desenhar e aplicar uma assinatura visual em PDF."""
from PyQt5.QtCore import Qt, QPoint
from PyQt5.QtGui import QPainter, QPen, QPixmap
from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
                             QSpinBox, QFileDialog, QMessageBox, QWidget)
from PyQt5.QtCore import QBuffer, QIODevice
from signature_service import apply_signature


class SignaturePad(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(480, 190)
        self.setStyleSheet("background:#fff; border:1px solid #465064; border-radius:8px;")
        self._pixmap = QPixmap(self.size())
        self._pixmap.fill(Qt.transparent)
        self._last_point = None
        self._has_stroke = False

    def resizeEvent(self, event):
        if self._pixmap.size() != self.size():
            new_pixmap = QPixmap(self.size())
            new_pixmap.fill(Qt.transparent)
            painter = QPainter(new_pixmap)
            painter.fillRect(self.rect(), Qt.white)
        painter.drawPixmap(0, 0, self._pixmap)
            painter.end()
            self._pixmap = new_pixmap
        super().resizeEvent(event)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self._last_point = event.pos()

    def mouseMoveEvent(self, event):
        if self._last_point is not None and event.buttons() & Qt.LeftButton:
            painter = QPainter(self._pixmap)
            pen = QPen(Qt.black, 3, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)
            painter.setPen(pen)
            painter.drawLine(self._last_point, event.pos())
            painter.end()
            self._last_point = event.pos()
            self._has_stroke = True
            self.update()

    def mouseReleaseEvent(self, event):
        self._last_point = None

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.drawPixmap(0, 0, self._pixmap)
        painter.end()

    def clear(self):
        self._pixmap.fill(Qt.transparent)
        self._has_stroke = False
        self.update()

    def png_bytes(self):
        buffer = QBuffer()
        buffer.open(QIODevice.WriteOnly)
        self._pixmap.save(buffer, "PNG")
        return bytes(buffer.data())


class SignatureDialog(QDialog):
    def __init__(self, pdf_path, parent=None):
        super().__init__(parent)
        self.pdf_path = pdf_path
        self.setWindowTitle("Assinar documento PDF")
        self.setMinimumWidth(540)
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Desenhe sua assinatura no espaço abaixo:"))
        self.pad = SignaturePad()
        layout.addWidget(self.pad)
        row = QHBoxLayout()
        row.addWidget(QLabel("Página:"))
        self.page_number = QSpinBox()
        self.page_number.setMinimum(1)
        self.page_number.setMaximum(999999)
        self.page_number.setValue(1)
        row.addWidget(self.page_number)
        row.addStretch()
        clear_btn = QPushButton("Limpar")
        clear_btn.clicked.connect(self.pad.clear)
        row.addWidget(clear_btn)
        layout.addLayout(row)
        note = QLabel("A assinatura inserida é visual e não equivale a uma assinatura digital certificada.")
        note.setWordWrap(True)
        note.setStyleSheet("color:#aeb6c5;")
        layout.addWidget(note)
        actions = QHBoxLayout()
        actions.addStretch()
        cancel_btn = QPushButton("Cancelar")
        cancel_btn.setStyleSheet("background:#343945;")
        cancel_btn.clicked.connect(self.reject)
        save_btn = QPushButton("Salvar PDF assinado")
        save_btn.clicked.connect(self._save)
        actions.addWidget(cancel_btn)
        actions.addWidget(save_btn)
        layout.addLayout(actions)

    def _save(self):
        if not self.pad._has_stroke:
            QMessageBox.warning(self, "Assinatura vazia", "Desenhe sua assinatura antes de salvar.")
            return
        output, _ = QFileDialog.getSaveFileName(
            self, "Salvar documento assinado", self.pdf_path.rsplit(".", 1)[0] + "_assinado.pdf",
            "Documento PDF (*.pdf)"
        )
        if not output:
            return
        if not output.lower().endswith(".pdf"):
            output += ".pdf"
        try:
            saved = apply_signature(self.pdf_path, self.pad.png_bytes(), output, self.page_number.value())
            QMessageBox.information(self, "Documento salvo", f"PDF assinado salvo em:\n{saved}")
            self.accept()
        except Exception as exc:
            QMessageBox.critical(self, "Não foi possível assinar", str(exc))

"""Operações de assinatura visual em PDFs. Não produz assinatura criptográfica."""
from pathlib import Path
import fitz


def apply_signature(pdf_path: str, signature_png: bytes, output_path: str,
                    page_number: int = 1, width: float = 170) -> str:
    """Incorpora uma imagem PNG de assinatura em uma página e salva em outro arquivo."""
    source = Path(pdf_path)
    destination = Path(output_path)
    if not source.is_file():
        raise FileNotFoundError(f"PDF não encontrado: {source}")
    if source.resolve() == destination.resolve():
        raise ValueError("O arquivo assinado deve ser salvo com outro nome.")
    if not signature_png:
        raise ValueError("A assinatura está vazia.")
    if destination.suffix.lower() != ".pdf":
        raise ValueError("O arquivo de destino precisa ter extensão .pdf.")
    if destination.exists():
        raise FileExistsError(f"O arquivo de destino já existe: {destination}")
    destination.parent.mkdir(parents=True, exist_ok=True)

    document = fitz.open(str(source))
    try:
        if page_number < 1 or page_number > document.page_count:
            raise ValueError(f"Página inválida. Informe um número entre 1 e {document.page_count}.")
        page = document[page_number - 1]
        rect = page.rect
        image_rect = fitz.Rect(
            max(24, rect.width - width - 42),
            max(24, rect.height - 105),
            rect.width - 42,
            rect.height - 42,
        )
        page.insert_image(image_rect, stream=signature_png, keep_proportion=True)
        document.save(str(destination), garbage=4, deflate=True)
    finally:
        document.close()
    return str(destination)

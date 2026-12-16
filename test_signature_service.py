import fitz
import pytest
from signature_service import apply_signature


def make_png():
    pixmap = fitz.Pixmap(fitz.csRGB, fitz.IRect(0, 0, 12, 12), True)
    pixmap.clear_with(0)
    return pixmap.tobytes('png')


def make_pdf(path, pages=2):
    doc = fitz.open()
    for _ in range(pages):
        doc.new_page()
    doc.save(path)
    doc.close()


def test_apply_signature_creates_copy_and_preserves_original(tmp_path):
    source, output = tmp_path / 'source.pdf', tmp_path / 'signed.pdf'
    make_pdf(source)
    result = apply_signature(str(source), make_png(), str(output), page_number=2)
    assert result == str(output)
    original, signed = fitz.open(source), fitz.open(output)
    assert original.page_count == signed.page_count == 2
    assert len(signed[1].get_images()) == 1
    original.close()
    signed.close()


def test_apply_signature_rejects_overwrite(tmp_path):
    source, output = tmp_path / 'source.pdf', tmp_path / 'signed.pdf'
    make_pdf(source)
    output.write_bytes(b'keep')
    with pytest.raises(FileExistsError):
        apply_signature(str(source), make_png(), str(output))


def test_apply_signature_rejects_invalid_page(tmp_path):
    source = tmp_path / 'source.pdf'
    make_pdf(source, pages=1)
    with pytest.raises(ValueError):
        apply_signature(str(source), make_png(), str(tmp_path / 'signed.pdf'), page_number=3)

# SignDocs

Aplicativo desktop em Python para visualizar e organizar documentos, com interface escura e fluxo de assinatura visual de PDFs.

## Funcionalidades

- Abertura de PDFs, documentos Office (via LibreOffice), arquivos TXT e imagens.
- Visualização multipágina com navegação e histórico local de arquivos recentes (SQLite).
- Interface dark em Qt, com menus e controles padronizados.
- Assinatura visual de PDF: desenhe a assinatura, escolha a página e salve uma cópia com sufixo `_assinado`.

## Instalação

Requisitos: Python 3.10+ e LibreOffice instalado para conversão de DOC/DOCX, XLS/XLSX e PPT/PPTX.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Testes

```bash
python -m pytest -v
```

## Sobre a assinatura

O recurso atual incorpora uma imagem da assinatura manuscrita ao PDF e preserva o arquivo original ao salvar em outro caminho. Trata-se de uma **assinatura eletrônica visual**, não de uma assinatura digital criptográfica com certificado ICP-Brasil e não realiza validação de identidade ou integridade criptográfica.

## Tecnologias

Python, PyQt5, PyMuPDF, SQLite, python-docx, openpyxl, python-pptx e pytest.

## Licença

MIT. Consulte `LICENSE`.

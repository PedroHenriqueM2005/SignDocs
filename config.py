import os

APP_NAME = "SignDocs"
APP_VERSION = "1.1.0"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CACHE_DIR = os.path.join(BASE_DIR, ".cache")
DB_PATH = os.path.join(BASE_DIR, "app_data.db")
os.makedirs(CACHE_DIR, exist_ok=True)

SUPPORTED_EXTENSIONS = {
    ".pdf": "pdf", ".docx": "office", ".doc": "office",
    ".xlsx": "office", ".xls": "office", ".pptx": "office",
    ".ppt": "office", ".txt": "text", ".jpg": "image",
    ".jpeg": "image", ".png": "image", ".bmp": "image",
}
RENDER_ZOOM = 2.0
THUMBNAIL_SIZE = (120, 160)
PAGE_CANVAS_SIZE = (827, 1169)
MAX_RECENT_FILES = 15

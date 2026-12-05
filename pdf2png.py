"""
PDF -> PNG: ném file PDF vào (kéo thả lên file này hoặc lên pdf2png.bat),
ảnh PNG được lưu cùng thư mục, cùng tên với PDF.
  - PDF 1 trang  -> ten.png
  - PDF nhiều trang -> ten_1.png, ten_2.png, ...
"""
import sys
import subprocess
from pathlib import Path

try:
    import fitz  # PyMuPDF
except ImportError:
    print("Đang cài thư viện PyMuPDF (chỉ lần đầu)...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pymupdf"])
    import fitz

DPI = 200  # tăng lên 300 nếu muốn ảnh nét hơn


def convert(pdf_path: Path) -> None:
    doc = fitz.open(pdf_path)
    n = len(doc)
    zoom = DPI / 72
    for i, page in enumerate(doc, start=1):
        pix = page.get_pixmap(matrix=fitz.Matrix(zoom, zoom), alpha=False)
        name = pdf_path.stem if n == 1 else f"{pdf_path.stem}_{i}"
        out = pdf_path.with_name(name + ".png")
        pix.save(out)
        print(f"  -> {out}")
    doc.close()


def main() -> None:
    files = [Path(a) for a in sys.argv[1:]]
    if not files:
        print("Hãy kéo thả file PDF vào file này.")
    for f in files:
        if f.suffix.lower() != ".pdf" or not f.is_file():
            print(f"Bỏ qua: {f}")
            continue
        print(f"Đang chuyển: {f.name}")
        try:
            convert(f)
        except Exception as e:
            print(f"  Lỗi: {e}")
    print("Xong!")


if __name__ == "__main__":
    main()
    if sys.platform == "win32":
        input("Nhấn Enter để đóng...")

"""Kiểm tra thư mục nộp bài của nhóm trước khi đẩy lên."""
from __future__ import annotations

from pathlib import Path

#: Tệp bắt buộc trong ``capstone/<ten-nhom>/``.
REQUIRED = ("REPORT.md", "cam-ket-nhom.md", "ban-do-vai-tro.md")


def check_submission(folder: str | Path) -> bool:
    """Kiểm tra đủ tệp và ``REPORT.md`` không còn ô trống ``…``.

    Chỉ kiểm hình thức (đủ tệp, đã điền); nội dung do giảng viên chấm theo ``Rubric.md``.

    Args:
        folder: đường dẫn ``capstone/<ten-nhom>``.

    Returns:
        True nếu sẵn sàng nộp.
    """
    folder = Path(folder)
    ok = True
    for name in REQUIRED:
        exists = (folder / name).exists()
        ok &= exists
        print(f"  [{'OK' if exists else 'THIẾU'}] {name}")
    report = folder / "REPORT.md"
    if report.exists():
        blanks = report.read_text(encoding="utf-8").count("…")
        if blanks:
            ok = False
            print(f"  [THIẾU] REPORT.md còn {blanks} chỗ '…' chưa điền")
    print("Sẵn sàng nộp" if ok else "Chưa đủ: bổ sung rồi chạy lại")
    return ok

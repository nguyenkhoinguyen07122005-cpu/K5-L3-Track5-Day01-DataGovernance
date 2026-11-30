"""Nạp dữ liệu giả lập CaseCo vào DuckDB và đối chiếu MANIFEST."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

#: Tên view DuckDB → đường dẫn CSV (tương đối với ``data/``).
TABLES: dict[str, str] = {
    "revenue_txn": "warehouse/revenue_txn.csv",
    "fct_revenue_daily": "warehouse/fct_revenue_daily.csv",
    "gl_revenue_monthly": "warehouse/gl_revenue_monthly.csv",
    "ref_partners": "warehouse/ref_partners.csv",
    "ref_cities": "warehouse/ref_cities.csv",
    "ref_services": "warehouse/ref_services.csv",
    "emails": "incident/emails.csv",
    "tickets": "incident/tickets.csv",
    "etl_job_log": "incident/etl_job_log.csv",
    "event_cards": "incident/event_cards.csv",
    "effort": "incident/incident_effort.csv",
    "assets": "assets/data_assets.csv",
    "cost_params": "params/cost_parameters.csv",
}


def connect(verbose: bool = True):
    """Mở một kết nối DuckDB trong bộ nhớ, mỗi bảng CSV là một view.

    Args:
        verbose: in danh sách view và số dòng.

    Returns:
        ``duckdb.DuckDBPyConnection`` dùng được với ``con.sql("...").df()``.
    """
    import duckdb

    con = duckdb.connect()
    for name, rel in TABLES.items():
        path = DATA / rel
        if not path.exists():
            raise FileNotFoundError(f"Thiếu {path}. Chạy: python scripts/prepare_data.py")
        con.sql(f"CREATE VIEW {name} AS SELECT * FROM read_csv_auto('{path.as_posix()}', header=true)")
        if verbose:
            n = con.sql(f"SELECT count(*) FROM {name}").fetchall()[0][0]
            print(f"  {name:<20} {n:>7} dòng")
    return con


def _sha256(path: Path) -> str:
    """Băm SHA-256 một tệp."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_manifest(verbose: bool = True) -> bool:
    """Đối chiếu từng tệp trong ``data/`` với ``data/MANIFEST.json`` (số dòng, byte, SHA-256).

    Args:
        verbose: in kết quả từng tệp.

    Returns:
        True nếu mọi tệp khớp.
    """
    manifest = json.loads((DATA / "MANIFEST.json").read_text(encoding="utf-8"))
    ok = True
    for f in manifest["files"]:
        path = DATA / f["path"]
        good = path.exists() and path.stat().st_size == f["bytes"] and _sha256(path) == f["sha256"]
        ok &= good
        if verbose:
            print(f"  [{'OK' if good else 'KHÁC'}] {f['path']}")
    if verbose:
        print("Khớp MANIFEST" if ok else "CẢNH BÁO: dữ liệu KHÁC manifest; dừng lại và báo giảng viên")
    return ok

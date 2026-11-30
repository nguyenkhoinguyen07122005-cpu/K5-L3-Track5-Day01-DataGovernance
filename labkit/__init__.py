"""labkit: công cụ nhỏ cho Lab Ngày 1 (Data Governance, CaseCo).

    import labkit as L
    con = L.connect()                      # mọi bảng CSV thành view DuckDB
    L.viz.revenue_weekly(con)              # triệu chứng: doanh thu kênh Ví theo tuần
    L.check_submission("capstone/ten-nhom")

Mọi hàm có docstring Google-style: ``help(L.connect)``.
"""
from . import viz
from .data import TABLES, check_manifest, connect
from .submit import check_submission

__all__ = ["TABLES", "check_manifest", "connect", "check_submission", "viz"]

"""Hình một dòng lệnh, viết cho người đọc không chuyên kỹ thuật.

Mỗi hình theo cùng một quy tắc: tiêu đề là một câu nói điều cần thấy, chỉ một màu
nhấn cho điểm quan trọng, phần còn lại màu xám, ghi chú đặt ngay trên hình.
Hình chỉ cho thấy triệu chứng; nguyên nhân là phần nhóm tự truy.
"""
from __future__ import annotations

ACCENT, MUTED, OK = "#c83538", "#b8c0cc", "#9bbf9b"


def _clean(ax):
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(left=False)


def revenue_weekly(con, channel: str = "VI", focus: str = "2026-02-23", ax=None):
    """Doanh thu theo tuần của một kênh như dashboard đang báo, tô đậm tuần cần xem.

    Chỉ vẽ các tuần đủ 7 ngày dữ liệu. Ghi chú mức thay đổi của tuần ``focus`` so với tuần trước.

    Args:
        con: kết nối từ ``labkit.connect()``.
        channel: mã kênh trong ``fct_revenue_daily`` (``VI`` là kênh Ví).
        focus: ngày thứ Hai của tuần cần tô đậm (YYYY-MM-DD).
        ax: trục matplotlib có sẵn; None thì tạo mới.

    Returns:
        Trục matplotlib đã vẽ.
    """
    import matplotlib.pyplot as plt

    df = con.sql(
        f"""SELECT date_trunc('week', booking_date) AS week, sum(revenue_vnd) / 1e6 AS rev
            FROM fct_revenue_daily WHERE channel = '{channel}'
            GROUP BY 1 HAVING count(DISTINCT booking_date) = 7 ORDER BY 1"""
    ).df()
    labels = [w.strftime("%d/%m") for w in df.week]
    i = labels.index(f"{focus[8:10]}/{focus[5:7]}")
    change = df.rev[i] / df.rev[i - 1] - 1
    if ax is None:
        _, ax = plt.subplots(figsize=(8, 4.2))
    colors = [ACCENT if k == i else MUTED for k in range(len(df))]
    ax.bar(labels, df.rev, color=colors, width=0.7)
    for k, v in enumerate(df.rev):
        ax.text(k, v + 3, f"{v:.0f}", ha="center", fontsize=9, color=ACCENT if k == i else "#555")
    ax.annotate(f"{change:+.0%} so với tuần trước", (i, df.rev.max() * 1.13), ha="center",
                fontsize=11, fontweight="bold", color=ACCENT)
    ax.set_ylim(0, df.rev.max() * 1.25)
    ax.set_yticks([])
    ax.set_xlabel("tuần bắt đầu từ thứ Hai", color="#555")
    ax.set_title(f"Dashboard: doanh thu kênh Ví tuần {labels[i]} giảm {abs(change):.0%}\n"
                 "triệu VND mỗi tuần", loc="left", fontsize=12)
    _clean(ax)
    return ax


def etl_status(con, ax=None):
    """Màn hình giám sát job nạp dữ liệu: mỗi ngày có báo lỗi hay không.

    Một ô là một ngày. Ngày có ít nhất một lần chạy lỗi tô màu đỏ, còn lại màu xanh.

    Args:
        con: kết nối từ ``labkit.connect()``.
        ax: trục matplotlib có sẵn; None thì tạo mới.

    Returns:
        Trục matplotlib đã vẽ.
    """
    import matplotlib.pyplot as plt
    from matplotlib.patches import Patch

    df = con.sql(
        """SELECT run_date,
                  max(CASE status WHEN 'FAILED' THEN 1 ELSE 0 END) AS level
           FROM etl_job_log GROUP BY 1 ORDER BY 1"""
    ).df()
    runs = con.sql("SELECT status, count(*) AS n FROM etl_job_log GROUP BY 1").df().set_index("status").n
    palette = [OK, ACCENT]
    if ax is None:
        _, ax = plt.subplots(figsize=(8, 4.2))
    ncol = 14
    for k, lv in enumerate(df.level):
        ax.add_patch(plt.Rectangle((k % ncol, -(k // ncol)), 0.9, 0.9, color=palette[int(lv)]))
    for r in range(0, len(df), ncol):
        ax.text(-0.3, -(r // ncol) + 0.45, df.run_date[r].strftime("%d/%m"), ha="right", va="center",
                fontsize=9, color="#555")
    ax.set_xlim(-2.2, ncol)
    ax.set_ylim(-(len(df) - 1) // ncol - 0.4, 1.4)
    ax.set_aspect("equal")
    ax.axis("off")
    n_fail = int(runs.get("FAILED", 0))
    ax.set_title(f"Job nạp dữ liệu: {n_fail} lần báo lỗi trong {len(df)} ngày chạy\n"
                 "mỗi ô là một ngày chạy", loc="left", fontsize=12)
    ax.legend(handles=[Patch(color=OK, label="không lỗi"), Patch(color=ACCENT, label="có lỗi")],
              loc="upper center", bbox_to_anchor=(0.5, 0.02), ncol=2, frameon=False, fontsize=9)
    return ax

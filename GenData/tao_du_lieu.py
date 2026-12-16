"""Sinh bộ dữ liệu mô phỏng: khảo sát sinh viên (dataset/sinh_vien.csv).

Dữ liệu là dữ liệu TỰ TẠO (mô phỏng), không phải số liệu khảo sát thật.
Cố định seed để chạy lại luôn ra đúng một file.
"""

from pathlib import Path

import numpy as np
import pandas as pd

SEED = 3031
N = 200
OUT = Path(__file__).resolve().parents[1] / "dataset" / "sinh_vien.csv"

rng = np.random.default_rng(SEED)

# --- Biến định tính ---
gioi_tinh = rng.choice(["Nam", "Nữ"], size=N, p=[0.6, 0.4])
nganh = rng.choice(
    ["Toán tin", "CNTT", "Kinh tế", "Cơ khí"], size=N, p=[0.25, 0.35, 0.2, 0.2]
)
lam_them = rng.choice(["Có", "Không"], size=N, p=[0.4, 0.6])

la_nam = gioi_tinh == "Nam"
co_lam_them = lam_them == "Có"

# --- Biến định lượng ---
# Chiều cao (cm): chuẩn theo từng giới
chieu_cao = np.where(la_nam, rng.normal(169, 6, N), rng.normal(157, 5.5, N))

# Cân nặng (kg): phụ thuộc tuyến tính vào chiều cao + nhiễu
can_nang = 0.75 * (chieu_cao - 100) + np.where(la_nam, 8, 2) + rng.normal(0, 6, N)

# Số giờ tự học mỗi tuần: sinh viên đi làm thêm học ít hơn một chút
gio_tu_hoc = rng.normal(16, 5, N) - np.where(co_lam_them, 3, 0)
gio_tu_hoc = np.clip(gio_tu_hoc, 1, None).round(1)

# Ba yếu tố học tập bổ sung, tính theo phần trăm hoặc giờ mỗi đêm
chuyen_can = rng.binomial(50, 0.85, N) * 2  # % trong 50 buổi học
hoan_thanh_bai = rng.binomial(20, 0.8, N) * 5  # % trong 20 bài tập
gio_ngu = np.clip(rng.normal(7, 0.9, N), 4, 10).round(1)

# GPA trước khi chặn biên. Các hệ số là giả định của mô phỏng.
gpa = (
    2.9
    + 0.06 * (gio_tu_hoc - 15)
    + 0.025 * (chuyen_can - 85)
    + 0.02 * (hoan_thanh_bai - 80)
    + 0.15 * (gio_ngu - 7)
    + rng.normal(0, 0.4, N)
)
gpa = np.clip(gpa, 1.0, 4.0)

df = pd.DataFrame(
    {
        "ma_sv": [f"SV{i:03d}" for i in range(1, N + 1)],
        "gioi_tinh": gioi_tinh,
        "nganh": nganh,
        "lam_them": lam_them,
        "chieu_cao_cm": chieu_cao.round(1),
        "can_nang_kg": can_nang.round(1),
        "gio_tu_hoc_tuan": gio_tu_hoc,
        "chuyen_can_pct": chuyen_can,
        "hoan_thanh_bai_pct": hoan_thanh_bai,
        "gio_ngu_dem": gio_ngu,
        "gpa": gpa.round(2),
    }
)

OUT.parent.mkdir(exist_ok=True)
# utf-8-sig để Excel mở không lỗi dấu tiếng Việt
df.to_csv(OUT, index=False, encoding="utf-8-sig")

print(f"Đã ghi {len(df)} dòng -> {OUT}")

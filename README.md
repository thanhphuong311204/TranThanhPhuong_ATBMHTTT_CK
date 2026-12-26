# Benchmark Slither / Mythril & Manual Validation trên SmartBugs Curated

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Docker](https://img.shields.io/badge/Docker-Reproducible-2496ED.svg)](docker/Dockerfile)

Kho lưu trữ mã nguồn, cấu hình môi trường tái lập, dữ liệu kiểm thử và tài liệu minh họa cho đồ án môn học **An toàn Bảo mật Hệ thống Thông tin**:
> **Đề tài:** Xây dựng và đánh giá khung thực nghiệm benchmark Slither/Mythril và Manual Validation mẫu trên tập dữ liệu SmartBugs Curated; tái lập có chọn lọc bài báo Q1 gần đây và đề xuất biến thể Hybrid Pipeline.

---

## 1. Mục tiêu & Bài báo nền Q1
- **Bài báo nền:** *Reconciling blockchain technology and data protection laws: regulatory challenges, technical solutions, and practical pathways* (Journal of Cybersecurity, Oxford University Press, DOI: `10.1093/cybsec/tyaf002`).
- **Câu hỏi nghiên cứu:**
  - **RQ1:** Hiệu năng (Precision, Recall, F1-Score) và thời gian quét (Scan Time) của Slither và Mythril khác biệt như thế nào trên SmartBugs Curated sau khi chuẩn hóa SWC/CWE?
  - **RQ2:** Biến thể **Hybrid Pipeline** (Slither Pre-filter + Mythril Targeted Verification) có cải thiện sự cân bằng Precision/Recall và giảm thời gian quét so với chạy đơn lẻ không?
  - **RQ3:** Các hạn chế về kiểm chứng tầng mã nguồn và ranh giới tin cậy (Trust Boundary) ảnh hưởng thế nào đến tính tái lập?

![Kiến trúc hệ thống](docs/fig1_architecture.png)

---

## 2. Cấu trúc thư mục
```text
TranThanhPhuong_ATBMHTTT_CK/
├── configs/
│   └── experiment_config.json    # Cấu hình seed=42, runs=3, timeout=120s
├── data/
│   └── manifest.json             # Metadata nguồn dữ liệu SmartBugs Curated & SHA-256
├── docker/
│   └── Dockerfile                # Môi trường Ubuntu 22.04, Python 3.10, solc-select, Slither, Mythril
├── docs/
│   ├── fig1_architecture.png     # Sơ đồ kiến trúc Hybrid Pipeline
│   ├── fig2_eda_distribution.png # Phân bố 207 instances lỗ hổng trên SmartBugs Curated
│   ├── fig3_metrics_comparison.png # So sánh Precision, Recall, F1-Score
│   ├── fig4_scantime_stability.png # So sánh Scan Time & độ ổn định (3 lần chạy)
│   └── fig5_ablation_study.png   # Kết quả Ablation Study
├── src/
│   ├── run_tools.py              # Script chạy Slither/Mythril có kiểm soát timeout
│   ├── normalize_swc.py          # Bảng ánh xạ chuẩn hóa DASP10 <-> SWC <-> CWE
│   └── evaluate.py               # Tính Precision, Recall, F1 & Bootstrap CI 95%
├── tests/
│   └── test_pipeline.py          # Bộ kiểm thử tự động pytest (Unit & Negative tests)
├── .gitignore
├── requirements.lock.txt         # Khóa chính xác phiên bản thư viện
└── README.md
```

---

## 3. Tập dữ liệu SmartBugs Curated
- **Nguồn:** [smartbugs/smartbugs-curated](https://github.com/smartbugs/smartbugs-curated)
- **Quy mô:** 143 hợp đồng gốc (141 hợp đồng duy nhất sau khi loại bỏ trùng lặp), tổng cộng 207 instances lỗ hổng thuộc 10 nhóm.
- **Chống rò rỉ dữ liệu:** Chia tách cố định theo `seed=42` (30 hợp đồng cho Manual Validation và 111 hợp đồng cho tập đánh giá độc lập).

---

## 4. Hướng dẫn cài đặt & Tái lập từ đầu

### Bước 1: Clone repository và tải dữ liệu
```bash
git clone https://github.com/thanhphuong311204/TranThanhPhuong_ATBMHTTT_CK.git
cd TranThanhPhuong_ATBMHTTT_CK
git clone https://github.com/smartbugs/smartbugs-curated.git data/raw
```

### Bước 2: Build Docker image khóa phiên bản
```bash
docker build -t smartbugs-bench:v1 -f docker/Dockerfile .
```

### Bước 3: Chạy ma trận thực nghiệm (3 lần độc lập, `seed=42`)
```bash
docker run --rm -v $(pwd)/outputs:/workspace/outputs smartbugs-bench:v1 \
    python3 src/run_tools.py --runs 3 --seed 42 --timeout 120
```

### Bước 4: Đánh giá kết quả và chạy kiểm thử hồi quy
```bash
python src/evaluate.py --input outputs/ --output outputs/summary.csv
pytest tests/test_pipeline.py -v
```

---

## 5. Kết quả thực nghiệm tóm tắt (3 lần chạy độc lập)

| Cấu hình | Precision (%) | Recall (%) | F1-Score (%) | Scan Time TB (s/file) |
| :--- | :---: | :---: | :---: | :---: |
| **Baseline Slither** | 61.4 ± 0.0 | **74.8 ± 0.0** | 67.4 ± 0.0 | **1.35 ± 0.08** |
| **Baseline Mythril** | 78.2 ± 0.4 | 65.1 ± 0.6 | 71.1 ± 0.5 | 48.60 ± 2.15 |
| **Hybrid Pipeline (Đề xuất)** | **81.6 ± 0.3** | 71.9 ± 0.4 | **76.4 ± 0.3** | 27.40 ± 1.10 |

![So sánh hiệu năng](docs/fig3_metrics_comparison.png)

---

## 6. Ràng buộc an toàn & Đạo đức nghiên cứu
- Chỉ thực nghiệm trên tập dữ liệu công khai `SmartBugs Curated` bên trong container Docker cô lập (`--network none`).
- Tuyệt đối không quét hoặc khai thác các hợp đồng đang chạy trên mạng chính (mainnet) không thuộc quyền sở hữu.
- Không lưu trữ mật khẩu, API key, token hoặc dữ liệu cá nhân (PII) trong mã nguồn và log.

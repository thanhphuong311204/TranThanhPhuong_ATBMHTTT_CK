# SmartBugs Curated Benchmark: Slither, Mythril & Hybrid Pipeline

Dự án xây dựng và đánh giá khung thực nghiệm tái lập (reproducible benchmark) cho hai công cụ phân tích lỗ hổng hợp đồng thông minh **Slither** (Static Analysis) và **Mythril** (Symbolic Execution), kết hợp với xác minh thủ công (Manual Validation) trên tập dữ liệu **SmartBugs Curated**.

## Cấu trúc thư mục
- `configs/`: Cấu hình thí nghiệm (`experiment_config.json`, `seed=42`, `timeout=120s`).
- `data/`: Manifest kiểm tra toàn vẹn dữ liệu (`manifest.json`) và danh sách phân tách chống rò rỉ (`clean_split.json`).
- `docs/`: Chứa các hình ảnh, sơ đồ kiến trúc và biểu đồ thực nghiệm (`fig1_architecture.png` ... `fig5_ablation_study.png`).
- `docker/`: `Dockerfile` khóa phiên bản Ubuntu 22.04, Python 3.10, `solc-select`, Slither 0.10.2, Mythril 0.24.7.
- `src/`: Mã nguồn chạy công cụ (`run_tools.py`), chuẩn hóa SWC/CWE (`normalize_swc.py`), biến thể Hybrid (`hybrid_pipeline.py`), và đánh giá (`evaluate.py`).
- `tests/`: Bộ kiểm thử tự động `pytest` và các hợp đồng đã vá lỗi (`fixed_contracts/`).
- `outputs/`: Thư mục lưu kết quả thô và log của 3 lần chạy độc lập.

## Hướng dẫn cài đặt và chạy
```bash
# 1. Tải dữ liệu SmartBugs Curated
git clone https://github.com/smartbugs/smartbugs-curated.git data/raw

# 2. Build Docker image khóa phiên bản
docker build -t smartbugs-bench:v1 -f docker/Dockerfile .

# 3. Chạy benchmark 3 lần độc lập (seed=42)
docker run --rm -v $(pwd)/outputs:/workspace/outputs smartbugs-bench:v1 python3 src/run_tools.py --runs 3 --seed 42 --timeout 120

# 4. Đánh giá và chạy kiểm thử hồi quy
python src/evaluate.py --input outputs/ --output outputs/summary.csv
pytest tests/test_pipeline.py -v
```

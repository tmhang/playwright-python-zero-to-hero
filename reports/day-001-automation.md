# Day 001 – Automation (Playwright Python)

## 1) Ôn 30’ (bắt buộc)
- Snippet hôm nay: Operators (arithmetic/comparison/logical)
- Kết quả:
  - [x] Viết xong
  - [x] Chạy pass (baseline + 4 run isolate)

## 2) Bài mới 60–90’ (bắt buộc)
- Concept: Operators (arithmetic/comparison/logical/assignment)
- Ví dụ: utils/day1_operators.py
- Tóm tắt 5 dòng:
  1) Comparison trả về bool, dùng để assert.
  2) Tách rule thành bool giúp debug nhanh.
  3) `and`/`or`/`not` dùng ghép điều kiện.
  4) strip() trước khi check chuỗi rỗng.
  5) Isolate: mỗi run chỉ đổi 1 biến.

## 3) BTVN (bắt buộc)
- Output: Baseline PASS + Run1/2/3/4 isolate đúng kỳ vọng

## 4) Lỗi gặp (bắt buộc)
- `SyntaxError` do nhầm `=` với `==`
- Fix: dùng `status_code == 200`, thống nhất tên biến snake_case

## 5) Output (bắt buộc)
- Commit/PR link:
PR #4 (code) : https://github.com/tmhang/playwright-python-zero-to-hero/pull/4
 PR #5 (clean report): https://github.com/tmhang/playwright-python-zero-to-hero/pull/5

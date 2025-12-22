# Day 001 — Operators (Toán tử) cho Automation

## Học gì
- Arithmetic: + - * / // %
- Comparison (-> bool): == != > >= < <=
- Logical: and / or / not
- Assignment basic: =, +=

## Ứng dụng trong automation
- Tách rule thành biến bool để dễ debug:
  - is_username_ok, is_password_ok, is_status_ok, is_cart_ok
- Ghép rule để ra quyết định:
  - login_ok = is_username_ok and is_password_ok
  - checkout_ok = is_status_ok and is_cart_ok
- Khi FAIL phải in “reason” theo rule fail (giống report).

## Lỗi đã gặp
- Nhầm `=` (gán) với `==` (so sánh)
- Biến phân biệt hoa/thường (status_code vs Status_code)

## Kết quả bài tập (isolation)
- Baseline: PASS cả login + checkout
- Run 1 (fail password): login FAIL, checkout PASS
- Run 2 (fail username): login FAIL, checkout PASS
- Run 3 (fail status): login PASS, checkout FAIL
- Run 4 (fail cart): login PASS, checkout FAIL

## Bài học 5 dòng
1) Comparison trả về bool, dùng cho assert.
2) Tách rule thành bool giúp biết fail do đâu.
3) `and` = tất cả đúng; `or` = 1 đúng; `not` = đảo.
4) strip() trước khi check string rỗng.
5) Mỗi lần test chỉ đổi 1 biến để isolate nguyên nhân.



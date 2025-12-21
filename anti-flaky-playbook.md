# Anti-Flaky Playbook (Playwright Python)

## Mục tiêu
- Giảm test “lúc pass lúc fail”.
- Mỗi lần flaky xảy ra: ghi rõ nguyên nhân + cách chặn tái diễn.

## Mục lục
1. Định nghĩa “flaky” trong repo này
2. Checklist chống flaky (trước khi merge)
3. Chẩn đoán nhanh theo triệu chứng
4. Quy tắc locator (ổn định)
5. Quy tắc wait/assert (không đoán mò)
6. Quy tắc test data & test isolation
7. Quy tắc môi trường chạy (local/CI)
8. Chuẩn ghi log khi fail (bắt buộc)
9. Postmortem mẫu (khi có flaky)

---

## 1) Định nghĩa “flaky” trong repo này
Một test được coi là flaky nếu:
- Chạy lại nhiều lần trên cùng môi trường cho kết quả không ổn định (pass/fail xen kẽ), hoặc
- Chỉ fail trên CI nhưng local pass mà không có thay đổi code liên quan.

---

## 2) Checklist chống flaky (trước khi merge)
### A. Locator
- [ ] Locator **duy nhất** (tránh strict mode violation)
- [ ] Ưu tiên selector ổn định (data-testid / role/name rõ ràng)
- [ ] Không dựa vào text “mơ hồ” (trùng nhiều chỗ)
- [ ] Không dùng selector quá dài/dễ vỡ (DOM đổi nhẹ là gãy)

### B. Wait / Assert
- [ ] Không dùng sleep bừa
- [ ] Dùng assert/expect để đồng bộ trạng thái trước khi click/type/assert
- [ ] Không click khi element chưa sẵn sàng (visibility/enable/attached)

### C. Isolation / State
- [ ] Test không phụ thuộc thứ tự chạy
- [ ] Không dùng chung state “bẩn” giữa tests
- [ ] Setup/teardown rõ ràng (dữ liệu vào/ra)

### D. Ổn định khi chạy nhiều lần
- [ ] Chạy lại test ít nhất 2 lần liên tiếp vẫn pass
- [ ] Nếu liên quan timing: ghi rõ “điểm race” và cách khóa lại bằng expect

---

## 3) Chẩn đoán nhanh theo triệu chứng
- TimeoutError (goto/locator):
  - [ ] Kiểm tra URL/route có ổn định không
  - [ ] Kiểm tra locator có đúng và duy nhất không
  - [ ] Kiểm tra đang chờ sai trạng thái (đã navigate chưa / đã render chưa)

- Strict mode violation:
  - [ ] Locator trả về >1 phần tử → làm locator cụ thể hơn (root hẹp lại / filter rõ hơn)

- Element not visible / detached:
  - [ ] UI re-render → cần expect đúng thời điểm trước khi thao tác
  - [ ] Tránh bắt locator quá sớm rồi thao tác muộn

---

## 4) Quy tắc locator (ổn định)
- [ ] Luôn xác định “root” ổn định trước (container/page section)
- [ ] Chỉ dùng text khi text là duy nhất và ít thay đổi
- [ ] Khi trùng: thêm điều kiện (role/name/parent scope) để còn 1 phần tử

---

## 5) Quy tắc wait/assert (không đoán mò)
- [ ] Trước click: đảm bảo element sẵn sàng (visible/enabled)
- [ ] Sau action: assert trạng thái kỳ vọng (URL/heading/message/element state)
- [ ] Nếu có navigation/popup: luôn đồng bộ bằng cơ chế chờ phù hợp (không đoán timing)

---

## 6) Quy tắc test data & test isolation
- [ ] Mỗi test tự chuẩn bị dữ liệu cần thiết hoặc dùng dữ liệu “đọc-only” ổn định
- [ ] Không dùng tài khoản/dữ liệu dễ bị thay đổi bởi test khác
- [ ] Nếu dùng chung account: quy ước reset state sau test

---

## 7) Quy tắc môi trường chạy (local/CI)
- [ ] Chạy được ở headless
- [ ] Không phụ thuộc độ phân giải cụ thể nếu không cần
- [ ] Ghi rõ biến môi trường cần có (nếu có) trong README

---

## 8) Chuẩn ghi log khi fail (bắt buộc)
Mỗi lần fail/flaky, phải ghi:
- Test name / file
- Error message (copy nguyên văn)
- Bước tái hiện (run command)
- Ảnh chụp / log (nếu có)
- Root cause (1 câu)
- Fix (1–3 gạch đầu dòng)
- Cách ngăn tái diễn (update locator / thêm expect / cô lập state)

---

## 9) Postmortem mẫu (khi có flaky)
- Ngày:
- Test:
- Triệu chứng:
- Root cause:
- Fix đã làm:
- Checklist nào bị vi phạm:
- Action để chặn tái diễn:
- Link commit/PR:

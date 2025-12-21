# Procrastination Rules (áp dụng cho Automation – Playwright Python)

## Nguyên tắc 0 (luật nền)
- Không output = chưa học.
- Mỗi buổi phải có 1 commit link trong file Day X.
- Không được “chuẩn bị thêm” nếu chưa có commit trong ngày.

---

## Rule 1 — 10 phút khởi động bắt buộc (Zero-Resistance Start)
Mỗi ngày chỉ cần bắt đầu bằng 10 phút:
- Mở repo
- Mở file `reports/day-XXX-automation.md`
- Điền 3 dòng:
  - Snippet hôm nay là gì
  - Concept hôm nay là gì
  - BTVN hôm nay là gì
Nếu xong 10 phút mà vẫn muốn nghỉ: được. Nhưng phải commit tối thiểu file Day X (stub).

**Checklist:**
- [ ] Mở repo
- [ ] Tạo/Update Day X
- [ ] Commit “Day X stub”

---

## Rule 2 — Một mục tiêu duy nhất: “1 test/pass” hoặc “1 bài chạy pass”
Không làm nhiều mục cùng lúc.
- Nếu đang ở Python phase: 1 bài chạy pass.
- Nếu đang ở Playwright phase: 1 test chạy pass.
Hết.

**Checklist:**
- [ ] Chỉ chọn 1 bài/test
- [ ] Run pass
- [ ] Run lại lần 2 vẫn pass

---

## Rule 3 — Chặn vòng lặp trì hoãn: “Học tiếp” bị cấm
Cụm từ bị cấm: “mai học tiếp”, “để tối”, “để rảnh”.
Thay bằng hành động tối thiểu:
- Tạo file Day X
- Viết snippet 10–20 dòng
- Chạy 1 lần
- Commit

---

## Rule 4 — Timebox cứng: 30’ ôn + 90’ bài mới (không mặc cả)
- 30’ ôn: viết lại 1 snippet không nhìn tài liệu
- 60–90’ bài mới: concept + ví dụ
Hết giờ là dừng, không “cố thêm” để rồi ngày mai đuối.

**Checklist:**
- [ ] Set timer 30’
- [ ] Set timer 90’
- [ ] Dừng đúng giờ

---

## Rule 5 — Chỉ được Google sau 15 phút tự vật lộn
Em không sợ khó → dùng đúng lợi thế:
- 15 phút đầu: tự đọc lỗi, tự thử 2 hướng fix
- Sau 15 phút mới tra tài liệu
- Tra xong phải ghi lại “cách fix” vào mục Lỗi gặp

**Checklist:**
- [ ] 15 phút tự xử
- [ ] Nếu tra: ghi lại 1 câu “root cause”
- [ ] Update Lỗi gặp

---

## Rule 6 — Không được “tối ưu framework” khi chưa đạt output tháng
Tối ưu/đẹp code là cạm bẫy trì hoãn.
Chỉ được refactor khi:
- Đã có output của milestone tháng hiện tại (đúng định nghĩa output).

**Checklist:**
- [ ] Output tháng xong chưa?
- [ ] Nếu chưa: cấm refactor

---

## Rule 7 — Nợ phải trả trong 24 giờ (Debt Payback)
Nếu hôm nay fail:
- Ngày mai buộc làm “bài bù” 45 phút trước bài mới:
  - sửa đúng lỗi hôm qua
  - chạy lại pass
  - commit “fix: …”

**Checklist:**
- [ ] Có fail hôm qua?
- [ ] Làm bù 45’
- [ ] Commit fix

---

## Rule 8 — Definition of Done (DoD) cho mỗi buổi
Một buổi chỉ DONE khi đủ 4 thứ:
1) Day X file có điền đủ 5 mục
2) Có 1 bài/test chạy pass
3) Có “Lỗi gặp” (hoặc ghi “Không”)
4) Có commit link

---

## Rule 9 — Hệ quả nếu phá luật (tự áp dụng, không thương lượng)
Nếu 2 ngày liên tiếp không có commit:
- Ngày thứ 3: chỉ làm “output tối thiểu” 60 phút
  - 1 snippet + 1 bài/test pass + 1 commit
Không học bài mới, không mở rộng.

---

## Rule 10 — Weekly review 10 phút (mỗi tuần đúng 3 câu)
- Done output gì?
- Fail vì gì?
- Tuần sau fix thế nào?

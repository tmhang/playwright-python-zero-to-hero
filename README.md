# playwright-python-framework

Repo tracking học + thực hành Automation (Playwright Python).

## Repo structure (bắt buộc)
- /pages
- /tests
- /data
- /utils
- /reports
- daily-template.md
- milestones.md
- anti-flaky-playbook.md

---

## Chạy local

### Thiếu: dependency file
Thiếu: `requirements.txt` hoặc `pyproject.toml` (nếu repo chưa có).
Nếu chưa có, cài tối thiểu theo hướng dẫn dưới.

### 1) Tạo môi trường Python
```bash
python -m venv .venv

Windows PowerShell:

.\.venv\Scripts\Activate.ps1


macOS/Linux:

source .venv/bin/activate

2) Cài packages tối thiểu
pip install -U pip
pip install pytest playwright
playwright install

3) Chạy test
pytest -q


Gợi ý:

Chạy 1 file:

pytest tests/<test_file>.py -q

Output tracking (bắt buộc)

Mỗi buổi học: dùng daily-template.md tạo entry Day X

Output phải có: commit link/PR link hoặc file note .md

CI placeholder (sẽ làm ở M10–M12)

Mục tiêu: pipeline chạy UI nightly + artifacts report

Thiếu: cấu hình CI cụ thể (tool/yaml) — sẽ thêm khi vào milestone M10–M12
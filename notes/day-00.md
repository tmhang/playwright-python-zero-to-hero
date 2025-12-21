Day-00 — Setup Playwright Python (Windows) + chạy pytest PASS

Mục tiêu: tạo project đúng cấu trúc → tạo venv → cài deps → cài browser → chạy pytest PASS.
Nếu Day-00 chưa PASS thì không học bài mới.

0) Điều kiện bắt buộc

Windows 10/11

Python (khuyến nghị 3.11/3.12; 3.13 vẫn dùng được)

VS Code

PowerShell

Git (nếu dùng repo)

Kiểm tra Python:

python --version
where python

1) Checklist nhanh (đã chạy thành công thì tick)

 Đứng đúng folder project root (có requirements.txt)

 Tạo venv .venv

 Activate venv thấy (.venv)

 pip install -r requirements.txt OK

 playwright install OK

 pytest -q PASS

2) Cấu trúc project tối thiểu (nhìn để nhớ)
playwright-python-hero/
  requirements.txt
  pytest.ini
  notes/
    day-00.md
  tests/
    unit/
      test_smoke.py


(Giai đoạn sau mới mở rộng thêm pages/src/data/reports.)

3) Nội dung file cần có
3.1 requirements.txt
pytest
playwright
pytest-playwright
python-dotenv

3.2 pytest.ini
[pytest]
addopts = -q
markers =
    smoke: quick smoke tests
    regression: full regression tests

4) Lệnh chạy chuẩn (Windows PowerShell)
4.1 Vào đúng thư mục project
cd $env:USERPROFILE\Desktop\playwright-python-hero
dir


Yêu cầu: trong dir phải thấy requirements.txt

4.2 Tạo venv + activate
python -m venv .venv
.\.venv\Scripts\activate


Yêu cầu: prompt có (.venv)

4.3 Cài dependencies
pip install -r requirements.txt

4.4 Cài browser cho Playwright
playwright install

5) Tạo test smoke để verify pytest PASS

Tạo file tests/unit/test_smoke.py:

def test_smoke():
    assert 1 == 1


Chạy:

pytest -q


Kỳ vọng: PASS

6) Lỗi thường gặp + cách xử nhanh
6.1 Could not open requirements file: requirements.txt

Sai thư mục hoặc chưa có file.

Chẩn đoán:

pwd
dir


Tìm requirements.txt trên Desktop:

cd $env:USERPROFILE\Desktop
dir -Recurse -Filter requirements.txt -ErrorAction SilentlyContinue


Nếu bị requirements.txt.txt:

dir requirements*
ren requirements.txt.txt requirements.txt

6.2 playwright command not found

Chưa activate venv hoặc chưa cài deps:

.\.venv\Scripts\activate
pip install -r requirements.txt

6.3 pytest không tìm thấy test

File phải bắt đầu test_

Nằm trong thư mục tests/

6.4 pip báo bản mới

Không liên quan. Update khi muốn:

python -m pip install --upgrade pip

7) Gói log khi cần nhờ debug (copy nguyên output)
pwd
dir
python --version
pytest -q
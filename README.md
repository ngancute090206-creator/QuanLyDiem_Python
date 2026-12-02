
# QUAN LY DIEM PYTHON

## 1. Gioi thieu du an

Du an QuanLyDiem_Python la chuong trinh quan ly diem hoc tap cua sinh vien bang Python.

Chuong trinh co cac chuc nang:
- Doc du lieu sinh vien tu tep CSV.
- Tinh diem trung binh.
- Xep loai sinh vien.
- Tim sinh vien co diem trung binh cao nhat.
- Luu bao cao ket qua hoc tap.

## 2. Yeu cau moi truong

- He dieu hanh: Linux/Ubuntu.
- Ngon ngu lap trinh: Python 3.

## 3. Cau truc thu muc

QuanLyDiem_Python/
|-- data/sinhvien.csv
|-- src/main.py
|-- tests/test_main.py
|-- result/baocao.txt
|-- README.md
|-- LICENSE
|-- .gitignore

## 4. Huong dan chay chuong trinh

Mo Terminal tai thu muc QuanLyDiem_Python.

Chay chuong trinh:

python3 src/main.py

Chay kiem thu:

python3 -m unittest discover -s tests

## 5. Du lieu dau vao va vi du ket qua

Du lieu dau vao nam trong tep data/sinhvien.csv.

Dinh dang:

ma_sv,ho_ten,diem_python,diem_cSDL

Vi du:

SV01,Nguyen An,8.0,7.5

Vi du ket qua:

SV01 | Nguyen An | 8.0 | 7.5 | 7.75 | Kha

Sinh vien co diem trung binh cao nhat:

SV02 Tran Binh 8.75

Bao cao duoc luu tai result/baocao.txt.

## 6. Thong tin tac gia

Ho va ten: Nguyễn Thị Kim Ngân
Ma sinh vien: 2400626
Lop: k4818 CNTT1

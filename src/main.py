
import csv

# Ham doc du lieu sinh vien
def doc_du_lieu():
    danh_sach = []

    try:
        with open("data/sinhvien.csv", "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for sv in reader:
                diem_python = float(sv["diem_python"])
                diem_csdl = float(sv["diem_cSDL"])

                if diem_python < 0 or diem_python > 10 or diem_csdl < 0 or diem_csdl > 10:
                    print("Loi: Diem khong hop le!")
                    return []

                sv["diem_python"] = diem_python
                sv["diem_cSDL"] = diem_csdl

                danh_sach.append(sv)

    except FileNotFoundError:
        print("Loi: Khong tim thay tep sinhvien.csv!")
        return []

    except (ValueError, KeyError):
        print("Loi: Du lieu diem khong hop le!")
        return []

    return danh_sach


# Ham tinh diem trung binh
def tinh_diem_trung_binh(diem_python, diem_csdl):
    return (diem_python + diem_csdl) / 2


# Ham xep loai sinh vien
def xep_loai(diem_tb):
    if diem_tb >= 8.0:
        return "Gioi"
    elif diem_tb >= 6.5:
        return "Kha"
    elif diem_tb >= 5.0:
        return "Trung binh"
    else:
        return "Yeu"


# Ham chinh
def main():
    danh_sach = doc_du_lieu()

    if not danh_sach:
        return

    print("MA SV | HO TEN | DIEM PYTHON | DIEM CSDL | DIEM TB | XEP LOAI")

    for sv in danh_sach:
        diem_tb = tinh_diem_trung_binh(
            sv["diem_python"],
            sv["diem_cSDL"]
        )

        sv["diem_tb"] = diem_tb

        print(
            sv["ma_sv"], "|",
            sv["ho_ten"], "|",
            sv["diem_python"], "|",
            sv["diem_cSDL"], "|",
            round(diem_tb, 2), "|",
            xep_loai(diem_tb)
        )

    sinh_vien_cao_nhat = danh_sach[0]

    for sv in danh_sach:
        if sv["diem_tb"] > sinh_vien_cao_nhat["diem_tb"]:
            sinh_vien_cao_nhat = sv

    print("\nSinh vien co diem trung binh cao nhat:")
    print(
        sinh_vien_cao_nhat["ma_sv"],
        sinh_vien_cao_nhat["ho_ten"],
        sinh_vien_cao_nhat["diem_tb"]
    )

    # Luu bao cao ket qua
    with open("result/baocao.txt", "w", encoding="utf-8") as file:
        file.write("BAO CAO KET QUA HOC TAP\n")
        file.write("Tong so sinh vien: " + str(len(danh_sach)) + "\n")
        file.write("Diem trung binh cao nhat: " + str(sinh_vien_cao_nhat["diem_tb"]) + "\n")
        file.write("Sinh vien dat ket qua cao nhat: " + sinh_vien_cao_nhat["ma_sv"] + " - " + sinh_vien_cao_nhat["ho_ten"] + "\n")


if __name__ == "__main__":
    main()

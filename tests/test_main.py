
import unittest
from src.main import tinh_diem_trung_binh, xep_loai


class TestQuanLyDiem(unittest.TestCase):

    # Kiem tra ham tinh diem trung binh
    def test_tinh_diem_trung_binh(self):
        self.assertEqual(tinh_diem_trung_binh(8.0, 6.0), 7.0)

    # Kiem tra ham xep loai
    def test_xep_loai(self):
        self.assertEqual(xep_loai(8.5), "Gioi")


if __name__ == "__main__":
    unittest.main()

# Đếm số lượng từng loại phương tiện
# Tính tổng MEU

from services.config_manager import ConfigManager


class MEUCalculator:

    def __init__(self):

        self.config = ConfigManager()

        self.cau_hinh = self.config.DocCauHinh()

    def DemPhuongTien(self, danh_sach_detection):

        ket_qua = {
            "xe_hai_banh": 0,
            "oto": 0,
            "xe_tai": 0,
            "xe_khach": 0
        }

        for doi_tuong in danh_sach_detection:

            ten_lop = doi_tuong["lop"]

            if ten_lop in ket_qua:
                ket_qua[ten_lop] += 1

        return ket_qua

    def TinhTongMEU(self, so_luong_phuong_tien):

        tong_meu = 0

        tong_meu += (
            so_luong_phuong_tien["xe_hai_banh"]
            * self.cau_hinh["meu_xe_hai_banh"]
        )

        tong_meu += (
            so_luong_phuong_tien["oto"]
            * self.cau_hinh["meu_oto"]
        )

        tong_meu += (
            so_luong_phuong_tien["xe_tai"]
            * self.cau_hinh["meu_xe_tai"]
        )

        tong_meu += (
            so_luong_phuong_tien["xe_khach"]
            * self.cau_hinh["meu_xe_khach"]
        )

        return round(tong_meu, 2)

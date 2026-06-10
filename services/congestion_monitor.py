# Theo dõi: MEU hiện tại -> So sánh ngưỡng -> Đếm thời gian duy trì -> Kết luận

import time

from services.config_manager import ConfigManager


class CongestionMonitor:

    def __init__(self):

        self.config = ConfigManager()

        self.cau_hinh = self.config.DocCauHinh()

        self.nguong_meu = self.cau_hinh["nguong_meu"]

        self.nguong_thoi_gian = self.cau_hinh["nguong_thoi_gian"]

        self.thoi_diem_bat_dau = None

        self.thoi_gian_duy_tri = 0

        self.co_dau_hieu_don_u = False

    def CapNhatTrangThai(self, tong_meu):

        if tong_meu >= self.nguong_meu:

            if self.thoi_diem_bat_dau is None:

                self.thoi_diem_bat_dau = time.time()

            self.thoi_gian_duy_tri = (
                time.time()
                - self.thoi_diem_bat_dau
            )

            if self.thoi_gian_duy_tri >= self.nguong_thoi_gian:

                self.co_dau_hieu_don_u = True

        else:

            self.DatLaiBoDem()

    def DatLaiBoDem(self):

        self.thoi_diem_bat_dau = None

        self.thoi_gian_duy_tri = 0

        self.co_dau_hieu_don_u = False

    def LayThoiGianDuyTri(self):

        return round(
            self.thoi_gian_duy_tri,
            1
        )

    def CoDauHieuDonU(self):

        return self.co_dau_hieu_don_u

    def LayTrangThai(self):

        if self.co_dau_hieu_don_u:

            return "Có dấu hiệu dồn ứ giao thông"

        return "Bình thường"
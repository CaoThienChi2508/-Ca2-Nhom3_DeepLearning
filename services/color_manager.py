# Đọc màu từ config/settings.json và trả về màu tương ứng

from services.config_manager import ConfigManager


class ColorManager:

    def __init__(self):

        self.config = ConfigManager()

        self.cau_hinh = self.config.DocCauHinh()

    def LayMauXeHaiBanh(self):

        return tuple(
            self.cau_hinh["mau_xe_hai_banh"]
        )

    def LayMauOto(self):

        return tuple(
            self.cau_hinh["mau_oto"]
        )

    def LayMauXeTai(self):

        return tuple(
            self.cau_hinh["mau_xe_tai"]
        )

    def LayMauXeKhach(self):

        return tuple(
            self.cau_hinh["mau_xe_khach"]
        )

    def LayMauTheoLoaiXe(self, ten_lop):

        if ten_lop == "xe_hai_banh":
            return self.LayMauXeHaiBanh()

        elif ten_lop == "oto":
            return self.LayMauOto()

        elif ten_lop == "xe_tai":
            return self.LayMauXeTai()

        elif ten_lop == "xe_khach":
            return self.LayMauXeKhach()

        return (255, 255, 255)
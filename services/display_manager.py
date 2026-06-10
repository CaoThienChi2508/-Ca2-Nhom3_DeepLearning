# Xử lý: Tên hiển thị

class DisplayManager:

    @staticmethod
    def LayTenHienThi(ten_lop):

        mapping = {

            "xe_hai_banh": "Phương Tiện Hai Bánh",

            "oto": "Ô Tô",

            "xe_tai": "Xe Tải",

            "xe_khach": "Xe Khách"
        }

        return mapping.get(
            ten_lop,
            ten_lop
        )

    @staticmethod
    def LayNhanBoundingBox(ten_lop):

        mapping = {

            "xe_hai_banh": "Hai Banh",

            "oto": "O To",

            "xe_tai": "Xe Tai",

            "xe_khach": "Xe Khach"
        }

        return mapping.get(
            ten_lop,
            ten_lop
        )
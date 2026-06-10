# Quản lý ROI đa giác: 
# Lưu các đỉnh ROI
# Vẽ ROI
# Kiểm tra ROI đã hoàn thành chưa
# Kiểm tra một điểm có nằm trong ROI hay không

import cv2
import numpy as np

NGUONG_DONG_ROI = 40

class ROIManager:

    def __init__(self):

        self.danh_sach_dinh = []

        self.roi_da_hoan_tat = False

    def ThemDinhROI(self, x, y):

        if self.roi_da_hoan_tat:
            return

        self.danh_sach_dinh.append(
            (x, y)
        )

    def DongROI(self):

        if len(self.danh_sach_dinh) >= 3:

            self.roi_da_hoan_tat = True

    def DatLaiROI(self):

        self.danh_sach_dinh.clear()

        self.roi_da_hoan_tat = False

    def DaCoROI(self):

        return self.roi_da_hoan_tat

    def LayDanhSachDinh(self):

        return self.danh_sach_dinh

    def VeROI(self, frame):

        if len(self.danh_sach_dinh) == 0:
            return frame

        for diem in self.danh_sach_dinh:

            cv2.circle(
                frame,
                diem,
                8, # Kích thước điểm
                (0, 255, 255),
                -1
            )

        if len(self.danh_sach_dinh) >= 2:

            for i in range(
                len(self.danh_sach_dinh) - 1
            ):

                cv2.line(
                    frame,
                    self.danh_sach_dinh[i],
                    self.danh_sach_dinh[i + 1],
                    (0, 255, 255),
                    4 # Độ dày nét ROI
                )

        if self.roi_da_hoan_tat:

            cv2.line(
                frame,
                self.danh_sach_dinh[-1],
                self.danh_sach_dinh[0],
                (0, 255, 255),
                4 # Độ dày nét ROI
            )

        return frame

    def NamTrongROI(self, x, y):

        if not self.roi_da_hoan_tat:

            return False

        roi_array = np.array(
            self.danh_sach_dinh,
            dtype=np.int32
        )

        ket_qua = cv2.pointPolygonTest(
            roi_array,
            (x, y),
            False
        )

        return ket_qua >= 0
    
    def SoLuongDinh(self):

        return len(
            self.danh_sach_dinh
        )
        
    def KiemTraDongROI(
        self,
        x,
        y,
        nguong=NGUONG_DONG_ROI
    ):

        if len(self.danh_sach_dinh) < 3:
            return False

        x0, y0 = self.danh_sach_dinh[0]

        khoang_cach = (
            (x - x0) ** 2
            +
            (y - y0) ** 2
        ) ** 0.5

        print(
            "Khoang cach:",
            khoang_cach
        )

        return khoang_cach <= nguong
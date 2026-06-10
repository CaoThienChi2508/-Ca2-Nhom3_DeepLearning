from ultralytics import YOLO

import cv2

from services.config_manager import ConfigManager
from services.color_manager import ColorManager
from services.display_manager import DisplayManager


class YOLODetector:

    def __init__(self):

        self.config = ConfigManager()

        self.cau_hinh = self.config.DocCauHinh()

        self.color_manager = ColorManager()

        duong_dan_model = (
            self.cau_hinh["duong_dan_model"]
        )

        self.model = YOLO(
            duong_dan_model
        )

        self.nguong_hien_nhan = (
            self.cau_hinh["nguong_hien_nhan"]
        )

    def ChuyenTenLop(self, ten_lop):

        mapping = {

            "motorcycle": "xe_hai_banh",

            "car": "oto",

            "truck": "xe_tai",

            "bus": "xe_khach"
        }

        return mapping.get(
            ten_lop,
            ten_lop
        )

    def NhanDien(self, frame, roi_manager=None):

        ket_qua = self.model(
            frame,
            verbose=False
        )

        danh_sach_detection = []

        for result in ket_qua:

            for box in result.boxes:

                x1, y1, x2, y2 = map(
                    int,
                    box.xyxy[0]
                )

                do_tin_cay = float(
                    box.conf[0]
                )

                class_id = int(
                    box.cls[0]
                )

                ten_lop_goc = (
                    self.model.names[class_id]
                )

                ten_lop = self.ChuyenTenLop(
                    ten_lop_goc
                )

                tam_x = (
                    x1 + x2
                ) // 2

                tam_y = (
                    y1 + y2
                ) // 2

                if roi_manager is not None:

                    if not roi_manager.NamTrongROI(
                        tam_x,
                        tam_y
                    ):
                        continue

                detection = {

                    "lop": ten_lop,

                    "do_tin_cay": do_tin_cay,

                    "bounding_box": [
                        x1,
                        y1,
                        x2,
                        y2
                    ]
                }

                danh_sach_detection.append(
                    detection
                )

        return danh_sach_detection

    def VeDetection(
        self,
        frame,
        danh_sach_detection
    ):

        hien_nhan = (
            len(danh_sach_detection)
            <= self.nguong_hien_nhan
        )

        for detection in danh_sach_detection:

            ten_lop = detection["lop"]

            x1, y1, x2, y2 = (
                detection["bounding_box"]
            )

            mau = (
                self.color_manager
                .LayMauTheoLoaiXe(
                    ten_lop
                )
            )

            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                mau,
                3 # Độ dày nét BoundingBox
            )

            if hien_nhan:

                ten_hien_thi = (
                    DisplayManager.LayNhanBoundingBox(
                        ten_lop
                    )
                )

                cv2.putText(
                    frame,
                    ten_hien_thi,
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1.0, # Kích thước tên nhãn
                    mau,
                    2
                )

        return frame
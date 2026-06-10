# Đọc frame -> YOLO -> Vẽ Bounding Box
# Đếm phương tiện
# Tính MEU

from services.yolo_detector import YOLODetector
from services.meu_calculator import MEUCalculator


class VideoProcessor:

    def __init__(self):

        self.detector = YOLODetector()

        self.meu_calculator = (
            MEUCalculator()
        )

    def XuLyFrame(
        self,
        frame,
        roi_manager
    ):

        danh_sach_detection = (
            self.detector.NhanDien(
                frame,
                roi_manager
            )
        )

        frame_da_ve = (
            self.detector.VeDetection(
                frame.copy(),
                danh_sach_detection
            )
        )

        thong_ke = (
            self.meu_calculator.DemPhuongTien(
                danh_sach_detection
            )
        )

        tong_meu = (
            self.meu_calculator.TinhTongMEU(
                thong_ke
            )
        )

        return (
            frame_da_ve,
            danh_sach_detection,
            thong_ke,
            tong_meu
        )
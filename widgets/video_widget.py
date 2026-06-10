# Tải video
# Đọc frame đầu tiên
# Hiển thị frame lên QLabel
# Đóng video
# Lấy frame tiếp theo

import cv2

from PyQt5.QtWidgets import QLabel
from PyQt5.QtGui import (
    QImage,
    QPixmap
)
from PyQt5.QtCore import Qt
from services.roi_manager import ROIManager

class VideoWidget(QLabel):

    def __init__(self):

        super().__init__()

        self.capture = None

        self.setAlignment(
            Qt.AlignCenter
        )

        self.setText(
            "VIDEO HIỂN THỊ TẠI ĐÂY"
        )

        self.setStyleSheet("""
            border: 2px solid gray;
            background-color: black;
            color: white;
        """)
        
        self.roi_manager = ROIManager()

        self.che_do_ve_roi = False

        self.frame_hien_tai = None
        
        self.callback_roi_da_dong = None
                
        self.chieu_rong_frame = 0
        self.chieu_cao_frame = 0

    def TaiVideo(self, duong_dan_video):

        self.capture = cv2.VideoCapture(
            duong_dan_video
        )

        if not self.capture.isOpened():

            return False

        thanh_cong, frame = (
            self.capture.read()
        )

        if not thanh_cong:

            return False

        self.HienThiFrame(
            frame
        )

        self.capture.set(
            cv2.CAP_PROP_POS_FRAMES,
            0
        )

        return True

    def LayFrameTiepTheo(self):

        if self.capture is None:

            return False, None

        return self.capture.read()

    def HienThiFrame(self, frame):
        
        self.frame_hien_tai = frame.copy()

        frame = self.roi_manager.VeROI(
            frame.copy()
        )

        frame_rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        chieu_cao, chieu_rong, kenh = (
            frame_rgb.shape
        )
        
        self.chieu_rong_frame = chieu_rong
        self.chieu_cao_frame = chieu_cao

        bytes_moi_dong = (
            kenh * chieu_rong
        )

        qimage = QImage(
            frame_rgb.data,
            chieu_rong,
            chieu_cao,
            bytes_moi_dong,
            QImage.Format_RGB888
        )

        pixmap = QPixmap.fromImage(
            qimage
        )

        pixmap = pixmap.scaled(
            self.size(),
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )

        self.setPixmap(
            pixmap
        )

    def DongVideo(self):

        if self.capture is not None:

            self.capture.release()

            self.capture = None

    def CoVideo(self):

        return (
            self.capture is not None
        )
        
    def BatCheDoVeROI(self):

        self.che_do_ve_roi = True


    def TatCheDoVeROI(self):

        self.che_do_ve_roi = False
        
    def mousePressEvent(self, event):

        if not self.che_do_ve_roi:
            return

        toa_do = self.ChuyenToaDoLabelSangFrame(
            event.pos().x(),
            event.pos().y()
        )

        if toa_do is None:
            return

        x, y = toa_do

        print("Click:", x, y)

        if self.roi_manager.KiemTraDongROI(
            x,
            y
        ):

            print("ROI DA DONG")

            self.roi_manager.DongROI()

            self.che_do_ve_roi = False

            if self.callback_roi_da_dong:

                self.callback_roi_da_dong()

        else:

            print("THEM DINH MOI")

            self.roi_manager.ThemDinhROI(
                x,
                y
            )

        if self.frame_hien_tai is not None:

            self.HienThiFrame(
                self.frame_hien_tai
            )
            
    def ChuyenToaDoLabelSangFrame(
        self,
        x_label,
        y_label
    ):

        if self.chieu_rong_frame == 0:
            return None

        ti_le = min(
            self.width() / self.chieu_rong_frame,
            self.height() / self.chieu_cao_frame
        )

        rong_hien_thi = (
            self.chieu_rong_frame * ti_le
        )

        cao_hien_thi = (
            self.chieu_cao_frame * ti_le
        )

        le_trai = (
            self.width() - rong_hien_thi
        ) / 2

        le_tren = (
            self.height() - cao_hien_thi
        ) / 2

        x_frame = (
            x_label - le_trai
        ) / ti_le

        y_frame = (
            y_label - le_tren
        ) / ti_le

        return (
            int(x_frame),
            int(y_frame)
        )
from PyQt5.QtWidgets import (
    QWidget,
    QPushButton,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QGroupBox,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QFileDialog
)

from PyQt5.QtCore import Qt
from PyQt5.QtCore import QTimer
from PyQt5.QtGui import QColor
from widgets.video_widget import VideoWidget
from workers.video_processor import VideoProcessor
from services.congestion_monitor import CongestionMonitor
from services.config_manager import ConfigManager

class VideoPage(QWidget):

    def __init__(self):

        super().__init__()

        self.config_manager = (
            ConfigManager()
        )

        self.cau_hinh = (
            self.config_manager.DocCauHinh()
        )

        self.KhoiTaoGiaoDien()

        self.video_processor = VideoProcessor()
        
        self.congestion_monitor = (
            CongestionMonitor()
        )

        self.timer_video = QTimer()

        self.timer_video.timeout.connect(
            self.CapNhatFrameVideo
        )
        
        self.KetNoiSuKien()

    def KhoiTaoGiaoDien(self):

        layout_chinh = QVBoxLayout()

        self.setLayout(layout_chinh)

        # =====================
        # Thanh công cụ
        # =====================

        layout_nut = QHBoxLayout()

        self.btn_tai_video = QPushButton(
            "Tải Video"
        )

        self.btn_ve_roi = QPushButton(
            "Vẽ ROI"
        )
        
        self.btn_xoa_roi = QPushButton(
            "Xóa ROI"
        )

        self.btn_nhan_dien = QPushButton(
            "Nhận Diện"
        )
        

        self.btn_dung = QPushButton(
            "Dừng"
        )

        layout_nut.addWidget(
            self.btn_tai_video
        )

        layout_nut.addWidget(
            self.btn_ve_roi
        )
        
        layout_nut.addWidget(
            self.btn_xoa_roi
        )

        layout_nut.addWidget(
            self.btn_nhan_dien
        )       

        layout_nut.addWidget(
            self.btn_dung
        )

        layout_chinh.addLayout(
            layout_nut
        )

        # =====================
        # Nội dung chính
        # =====================

        layout_noi_dung = QHBoxLayout()

        layout_chinh.addLayout(
            layout_noi_dung
        )

        # =====================
        # Khung video
        # =====================

        self.label_video = VideoWidget()

        self.label_video.callback_roi_da_dong = (
            self.CapNhatROIHoanTat
        )

        self.label_video.setMinimumSize(
            900,
            650
        )

        layout_noi_dung.addWidget(
            self.label_video,
            4
        )

        # =====================
        # Khung thông tin
        # =====================

        khung_thong_tin = QGroupBox(
            "THÔNG TIN NHẬN DIỆN"
        )

        layout_thong_tin = QVBoxLayout()

        khung_thong_tin.setLayout(
            layout_thong_tin
        )

        # ROI

        self.label_roi = QLabel(
            "ROI: Chưa chọn"
        )

        layout_thong_tin.addWidget(
            self.label_roi
        )

        # =====================
        # Bảng thống kê
        # =====================

        self.bang_phuong_tien = QTableWidget()

        self.bang_phuong_tien.setColumnCount(
            3
        )

        self.bang_phuong_tien.setRowCount(
            4
        )

        self.bang_phuong_tien.setHorizontalHeaderLabels(
            [
                "Màu",
                "Loại Phương Tiện",
                "Số Lượng"
            ]
        )

        header = self.bang_phuong_tien.horizontalHeader()

        header.setSectionResizeMode(
            0,
            QHeaderView.Fixed
        )

        header.setSectionResizeMode(
            1,
            QHeaderView.Stretch
        )

        header.setSectionResizeMode(
            2,
            QHeaderView.Fixed
        )
        
        self.bang_phuong_tien.setColumnWidth(
            0,
            40
        )

        self.bang_phuong_tien.setColumnWidth(
            2,
            70
        )

        du_lieu = [

            (
                QColor(0,255,0),
                "Hai Bánh"
            ),

            (
                QColor(0,0,255),
                "Ô Tô"
            ),

            (
                QColor(255,165,0),
                "Xe Tải"
            ),

            (
                QColor(255,0,0),
                "Xe Khách"
            )
        ]

        for dong, (mau, ten) in enumerate(du_lieu):

            item_mau = QTableWidgetItem()

            item_mau.setBackground(
                mau
            )

            self.bang_phuong_tien.setItem(
                dong,
                0,
                item_mau
            )

            self.bang_phuong_tien.setItem(
                dong,
                1,
                QTableWidgetItem(ten)
            )

            self.bang_phuong_tien.setItem(
                dong,
                2,
                QTableWidgetItem("0")
            )
            
            self.bang_phuong_tien.verticalHeader().setVisible(False)

        layout_thong_tin.addWidget(
            self.bang_phuong_tien
        )

        # =====================
        # Tổng MEU
        # =====================

        self.label_tong_meu = QLabel(
            "Tổng MEU: 0"
        )

        layout_thong_tin.addWidget(
            self.label_tong_meu
        )

        # =====================
        # Ngưỡng MEU
        # =====================

        self.label_nguong_meu = QLabel(
            f"Ngưỡng MEU: "
            f"{self.cau_hinh['nguong_meu']}"
        )

        layout_thong_tin.addWidget(
            self.label_nguong_meu
        )

        # =====================
        # Thời gian duy trì
        # =====================

        self.label_thoi_gian = QLabel(
            "Thời Gian Duy Trì: 0.0 giây"
        )

        layout_thong_tin.addWidget(
            self.label_thoi_gian
        )

        # =====================
        # Trạng thái
        # =====================

        self.label_trang_thai = QLabel(
            "Trạng Thái: Bình thường"
        )

        layout_thong_tin.addWidget(
            self.label_trang_thai
        )

        layout_thong_tin.addStretch()

        layout_noi_dung.addWidget(
            khung_thong_tin,
            1
        )
        
    def KetNoiSuKien(self):

        self.btn_tai_video.clicked.connect(
            self.TaiVideo
        )
        
        self.btn_ve_roi.clicked.connect(
            self.BatDauVeROI
        )

        self.btn_xoa_roi.clicked.connect(
            self.XoaROI
        )
        
        self.btn_nhan_dien.clicked.connect(
            self.BatDauNhanDien
        )
        
        self.btn_dung.clicked.connect(
            self.DungNhanDien
        )

    def TaiVideo(self):

        duong_dan_video, _ = QFileDialog.getOpenFileName(
            self,
            "Chọn Video",
            "",
            "Video Files (*.mp4 *.avi *.mov *.mkv)"
        )

        if not duong_dan_video:
            return

        thanh_cong = self.label_video.TaiVideo(
            duong_dan_video
        )
        
        if thanh_cong:

            self.label_roi.setText(
                "ROI: Chưa chọn"
            )

            self.timer_video.stop()

            self.congestion_monitor.DatLaiBoDem()

            self.label_thoi_gian.setText(
                "Thời Gian Duy Trì: 0.0 giây"
            )

            self.label_trang_thai.setText(
                "Trạng Thái: Bình thường"
            )

            print(
                "Đã tải video:",
                duong_dan_video
            )

        else:

            print(
                "Không thể mở video"
            )
        
    def BatDauVeROI(self):

        if not self.label_video.CoVideo():
            return

        self.label_video.BatCheDoVeROI()

        self.label_video.mouseReleaseEvent = (
            lambda event:
            self.KiemTraROIHoanTat(event)
        )
        
    def CapNhatROIHoanTat(self):

        self.label_roi.setText(
            "ROI: Đã chọn"
        )
        
    def XoaROI(self):

        self.label_video.roi_manager.DatLaiROI()

        if self.label_video.frame_hien_tai is not None:

            self.label_video.HienThiFrame(
                self.label_video.frame_hien_tai
            )

        self.label_roi.setText(
            "ROI: Chưa chọn"
        )
        
    def CapNhatTrangThaiROI(self):

        if self.label_video.roi_manager.DaCoROI():

            self.label_roi.setText(
                "ROI: Đã chọn"
            )

        else:

            self.label_roi.setText(
                "ROI: Chưa chọn"
            )
            
    def KiemTraROIHoanTat(self, event):

        self.label_video.mousePressEvent(event)

        self.CapNhatTrangThaiROI()
        
    def BatDauNhanDien(self):

        if not self.label_video.CoVideo():

            print(
                "Chưa tải video"
            )

            return

        if not self.label_video.roi_manager.DaCoROI():

            print(
                "Chưa chọn ROI"
            )

            return

        self.timer_video.start(
            30
        )
        
    def CapNhatFrameVideo(self):

        thanh_cong, frame = (
            self.label_video.LayFrameTiepTheo()
        )

        if not thanh_cong:

            self.timer_video.stop()

            return

        (
            frame_da_ve,
            danh_sach_detection,
            thong_ke,
            tong_meu
        ) = (
            self.video_processor.XuLyFrame(
                frame,
                self.label_video.roi_manager
            )
        )

        self.label_video.HienThiFrame(
            frame_da_ve
        )

        self.CapNhatThongKe(
            thong_ke,
            tong_meu
        )

        self.congestion_monitor.CapNhatTrangThai(
            tong_meu
        )

        self.label_thoi_gian.setText(
            f"Thời Gian Duy Trì: "
            f"{self.congestion_monitor.LayThoiGianDuyTri()} giây"
        )

        trang_thai = (
            self.congestion_monitor.LayTrangThai()
        )

        self.label_trang_thai.setText(
            f"Trạng Thái: {trang_thai}"
        )

        if self.congestion_monitor.CoDauHieuDonU():

            self.label_trang_thai.setStyleSheet("""
                color: red;
                font-weight: bold;
                font-size: 14px;
            """)

        else:

            self.label_trang_thai.setStyleSheet("""
                color: green;
                font-weight: bold;
                font-size: 14px;
            """)
        
    def CapNhatThongKe(
        self,
        thong_ke,
        tong_meu
    ):
        
        self.congestion_monitor.CapNhatTrangThai(
            tong_meu
        )

        self.bang_phuong_tien.setItem(
            0,
            2,
            QTableWidgetItem(
                str(
                    thong_ke["xe_hai_banh"]
                )
            )
        )

        self.bang_phuong_tien.setItem(
            1,
            2,
            QTableWidgetItem(
                str(
                    thong_ke["oto"]
                )
            )
        )

        self.bang_phuong_tien.setItem(
            2,
            2,
            QTableWidgetItem(
                str(
                    thong_ke["xe_tai"]
                )
            )
        )

        self.bang_phuong_tien.setItem(
            3,
            2,
            QTableWidgetItem(
                str(
                    thong_ke["xe_khach"]
                )
            )
        )

        self.label_tong_meu.setText(
            f"Tổng MEU: {tong_meu}"
        )
        
        self.label_thoi_gian.setText(
            f"Thời Gian Duy Trì: "
            f"{self.congestion_monitor.LayThoiGianDuyTri()} giây"
        )
        
        self.label_trang_thai.setText(
            f"Trạng Thái: "
            f"{self.congestion_monitor.LayTrangThai()}"
        )
        
    def DungNhanDien(self):

        self.timer_video.stop()

        self.congestion_monitor.DatLaiBoDem()

        self.label_thoi_gian.setText(
            "Thời Gian Duy Trì: 0.0 giây"
        )

        self.label_trang_thai.setText(
            "Trạng Thái: Bình thường"
        )

        print(
            "Đã dừng nhận diện"
        )
        
    def TaiLaiCauHinh(self):

        print("TAI LAI CAU HINH")
        
        self.cau_hinh = (
            self.config_manager.DocCauHinh()
        )

        self.label_nguong_meu.setText(
            f"Ngưỡng MEU: "
            f"{self.cau_hinh['nguong_meu']}"
        )

        self.congestion_monitor.nguong_meu = (
            self.cau_hinh["nguong_meu"]
        )

        self.congestion_monitor.nguong_thoi_gian = (
            self.cau_hinh["nguong_thoi_gian"]
        )

        print(
            "Đã tải lại cấu hình"
        )
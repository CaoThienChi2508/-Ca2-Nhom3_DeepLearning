import cv2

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

from PyQt5.QtGui import (
    QImage,
    QPixmap,
    QColor
)

from PyQt5.QtCore import Qt

from workers.video_processor import VideoProcessor
from services.roi_manager import ROIManager
from widgets.video_widget import VideoWidget

class ImagePage(QWidget):

    def __init__(self):

        super().__init__()

        self.anh_hien_tai = None

        self.video_processor = (
            VideoProcessor()
        )
        
        self.roi_manager = ROIManager()

        self.KhoiTaoGiaoDien()

        self.KetNoiSuKien()

    def KhoiTaoGiaoDien(self):

        layout_chinh = QVBoxLayout()

        self.setLayout(
            layout_chinh
        )

        # =====================
        # Nút
        # =====================

        layout_nut = QHBoxLayout()

        self.btn_tai_anh = QPushButton(
            "Tải Ảnh"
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

        layout_nut.addWidget(
            self.btn_tai_anh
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

        layout_chinh.addLayout(
            layout_nut
        )

        # =====================
        # Nội dung
        # =====================

        layout_noi_dung = QHBoxLayout()

        layout_chinh.addLayout(
            layout_noi_dung
        )

        # =====================
        # Ảnh
        # =====================

        self.label_anh = VideoWidget()

        self.label_anh.setMinimumSize(
            900,
            650
        )

        self.label_anh.setAlignment(
            Qt.AlignCenter
        )

        self.label_anh.setText(
            "ẢNH HIỂN THỊ TẠI ĐÂY"
        )

        self.label_anh.setStyleSheet("""
            border: 2px solid gray;
            background-color: black;
            color: white;
        """)

        layout_noi_dung.addWidget(
            self.label_anh,
            4
        )

        # =====================
        # Thống kê
        # =====================

        khung_thong_tin = QGroupBox(
            "THÔNG TIN NHẬN DIỆN"
        )

        layout_thong_tin = QVBoxLayout()

        khung_thong_tin.setLayout(
            layout_thong_tin
        )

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
                "Loại",
                "Số Lượng"
            ]
        )

        self.bang_phuong_tien.verticalHeader().setVisible(
            False
        )

        du_lieu = [

            (QColor(0,255,0),"Hai Bánh"),

            (QColor(0,0,255),"Ô Tô"),

            (QColor(255,165,0),"Xe Tải"),

            (QColor(255,0,0),"Xe Khách")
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

        layout_thong_tin.addWidget(
            self.bang_phuong_tien
        )

        self.label_tong_meu = QLabel(
            "Tổng MEU: 0"
        )

        layout_thong_tin.addWidget(
            self.label_tong_meu
        )

        layout_thong_tin.addStretch()

        layout_noi_dung.addWidget(
            khung_thong_tin,
            1
        )

    def KetNoiSuKien(self):

        self.btn_tai_anh.clicked.connect(
            self.TaiAnh
        )
        
        self.btn_ve_roi.clicked.connect(
            self.BatDauVeROI
        )

        self.btn_xoa_roi.clicked.connect(
            self.XoaROI
        )

        self.btn_nhan_dien.clicked.connect(
            self.NhanDienAnh
        )
        
    def TaiAnh(self):

        duong_dan_anh, _ = QFileDialog.getOpenFileName(
            self,
            "Chọn Ảnh",
            "",
            "Image Files (*.jpg *.jpeg *.png *.bmp)"
        )

        if not duong_dan_anh:
            return

        self.anh_hien_tai = cv2.imread(
            duong_dan_anh
        )

        if self.anh_hien_tai is None:

            print(
                "Không thể đọc ảnh"
            )

            return
        
        self.label_anh.roi_manager.DatLaiROI() # Xóa ROI cũ
        
        self.DatLaiThongKe()

        self.label_anh.frame_hien_tai = (
            self.anh_hien_tai.copy()
        )

        self.HienThiAnh(
            self.anh_hien_tai
        )

        print(
            "Đã tải ảnh:",
            duong_dan_anh
        )
        
    def HienThiAnh(self, anh):

        self.label_anh.HienThiFrame(
            anh
        )
        
    def NhanDienAnh(self):

        if self.anh_hien_tai is None:

            print(
                "Chưa tải ảnh"
            )

            return

        if not self.label_anh.roi_manager.DaCoROI():

            print(
                "Chưa chọn ROI"
            )

            return

        (
            anh_da_ve,
            danh_sach_detection,
            thong_ke,
            tong_meu
        ) = (
            self.video_processor.XuLyFrame(
                self.anh_hien_tai.copy(),
                self.label_anh.roi_manager
            )
        )

        self.HienThiAnh(
            anh_da_ve
        )

        self.CapNhatThongKe(
            thong_ke,
            tong_meu
        )

        print(
            "Đã nhận diện ảnh"
        )
        
    def CapNhatThongKe(
        self,
        thong_ke,
        tong_meu
    ):

        mapping = [

            "xe_hai_banh",

            "oto",

            "xe_tai",

            "xe_khach"
        ]

        for dong, ten_lop in enumerate(
            mapping
        ):

            self.bang_phuong_tien.setItem(
                dong,
                2,
                QTableWidgetItem(
                    str(
                        thong_ke[ten_lop]
                    )
                )
            )

        self.label_tong_meu.setText(
            f"Tổng MEU: {tong_meu}"
        )
    
    def BatDauVeROI(self):

        if self.anh_hien_tai is None:
            return

        self.label_anh.BatCheDoVeROI()
        
    def XoaROI(self):

        self.label_anh.roi_manager.DatLaiROI()

        if self.anh_hien_tai is not None:

            self.HienThiAnh(
                self.anh_hien_tai
            )
            
    def DatLaiThongKe(self):

        for dong in range(4):

            self.bang_phuong_tien.setItem(
                dong,
                2,
                QTableWidgetItem("0")
            )

        self.label_tong_meu.setText(
            "Tổng MEU: 0"
        )
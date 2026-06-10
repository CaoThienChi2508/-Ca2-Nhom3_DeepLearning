from PyQt5.QtWidgets import (
    QMainWindow,
    QWidget,
    QPushButton,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QStackedWidget
)

from PyQt5.QtCore import Qt
from ui.video_page import VideoPage
from ui.settings_page import SettingsPage
from ui.image_page import ImagePage

class MainWindow(QMainWindow):

    def __init__(self):

        super().__init__()

        self.setWindowTitle(
            "Hệ Thống Cảnh Báo Dấu Hiệu Dồn Ứ Giao Thông"
        )

        self.resize(
            1400,
            800
        )

        self.KhoiTaoGiaoDien()

    def KhoiTaoGiaoDien(self):

        widget_trung_tam = QWidget()

        self.setCentralWidget(
            widget_trung_tam
        )

        layout_chinh = QHBoxLayout()

        widget_trung_tam.setLayout(
            layout_chinh
        )

        layout_menu = QVBoxLayout()

        self.btn_video = QPushButton(
            "📹 Nhận Diện Video"
        )

        self.btn_anh = QPushButton(
            "🖼 Nhận Diện Ảnh"
        )

        self.btn_cau_hinh = QPushButton(
            "⚙ Cấu Hình"
        )

        layout_menu.addWidget(
            self.btn_video
        )

        layout_menu.addWidget(
            self.btn_anh
        )

        layout_menu.addWidget(
            self.btn_cau_hinh
        )

        layout_menu.addStretch()

        self.stacked_widget = (
            QStackedWidget()
        )

        self.trang_video = VideoPage()

        self.trang_anh = ImagePage()

        self.trang_cau_hinh = SettingsPage()
        
        self.trang_cau_hinh.callback_luu_cau_hinh = (
            self.trang_video.TaiLaiCauHinh
        )
        
        self.stacked_widget.addWidget(
            self.trang_video
        )

        self.stacked_widget.addWidget(
            self.trang_anh
        )

        self.stacked_widget.addWidget(
            self.trang_cau_hinh
        )

        self.btn_video.clicked.connect(
            lambda:
            self.stacked_widget.setCurrentIndex(0)
        )

        self.btn_anh.clicked.connect(
            lambda:
            self.stacked_widget.setCurrentIndex(1)
        )

        self.btn_cau_hinh.clicked.connect(
            lambda:
            self.stacked_widget.setCurrentIndex(2)
        )

        layout_chinh.addLayout(
            layout_menu,
            1
        )

        layout_chinh.addWidget(
            self.stacked_widget,
            5
        )

    
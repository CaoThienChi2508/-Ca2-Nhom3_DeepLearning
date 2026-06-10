from PyQt5.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QFormLayout,
    QMessageBox,
    QGroupBox,
    QFormLayout
)

from services.config_manager import ConfigManager


class SettingsPage(QWidget):

    def __init__(self):

        super().__init__()

        self.config_manager = (
            ConfigManager()
        )

        self.cau_hinh = (
            self.config_manager.DocCauHinh()
        )
        
        self.callback_luu_cau_hinh = None

        self.KhoiTaoGiaoDien()

        self.HienThiCauHinh()        
        
    def KhoiTaoGiaoDien(self):

        layout_chinh = QVBoxLayout()

        self.setLayout(
            layout_chinh
        )

        # =====================
        # KHỐI NGƯỠNG
        # =====================

        khung_nguong = QGroupBox(
            "THIẾT LẬP NGƯỠNG"
        )

        layout_nguong = QFormLayout()

        khung_nguong.setLayout(
            layout_nguong
        )

        self.input_nguong_meu = (
            QLineEdit()
        )

        self.input_nguong_thoi_gian = (
            QLineEdit()
        )

        layout_nguong.addRow(
            "Ngưỡng MEU:",
            self.input_nguong_meu
        )

        layout_nguong.addRow(
            "Thời Gian Duy Trì (giây):",
            self.input_nguong_thoi_gian
        )

        layout_chinh.addWidget(
            khung_nguong
        )

        # =====================
        # KHỐI MEU
        # =====================

        khung_meu = QGroupBox(
            "HỆ SỐ QUY ĐỔI MEU"
        )

        layout_meu = QFormLayout()

        khung_meu.setLayout(
            layout_meu
        )

        self.input_meu_xe_hai_banh = (
            QLineEdit()
        )

        self.input_meu_oto = (
            QLineEdit()
        )

        self.input_meu_xe_tai = (
            QLineEdit()
        )

        self.input_meu_xe_khach = (
            QLineEdit()
        )

        layout_meu.addRow(
            "Xe Hai Bánh:",
            self.input_meu_xe_hai_banh
        )

        layout_meu.addRow(
            "Ô Tô:",
            self.input_meu_oto
        )

        layout_meu.addRow(
            "Xe Tải:",
            self.input_meu_xe_tai
        )

        layout_meu.addRow(
            "Xe Khách:",
            self.input_meu_xe_khach
        )

        layout_chinh.addWidget(
            khung_meu
        )

        # =====================
        # Nút lưu
        # =====================

        self.btn_luu = QPushButton(
            "Lưu Cấu Hình"
        )

        self.btn_luu.setMinimumHeight(
            40
        )

        layout_chinh.addWidget(
            self.btn_luu
        )

        layout_chinh.addStretch()

        self.btn_luu.clicked.connect(
            self.LuuCauHinh
        )

    def HienThiCauHinh(self):

        self.input_nguong_meu.setText(
            str(
                self.cau_hinh["nguong_meu"]
            )
        )

        self.input_nguong_thoi_gian.setText(
            str(
                self.cau_hinh["nguong_thoi_gian"]
            )
        )

        self.input_meu_xe_hai_banh.setText(
            str(
                self.cau_hinh["meu_xe_hai_banh"]
            )
        )

        self.input_meu_oto.setText(
            str(
                self.cau_hinh["meu_oto"]
            )
        )

        self.input_meu_xe_tai.setText(
            str(
                self.cau_hinh["meu_xe_tai"]
            )
        )

        self.input_meu_xe_khach.setText(
            str(
                self.cau_hinh["meu_xe_khach"]
            )
        )
    
    def LuuCauHinh(self):

        try:

            cau_hinh_moi = {

                "duong_dan_model":
                self.cau_hinh["duong_dan_model"],

                "nguong_meu":
                float(
                    self.input_nguong_meu.text()
                ),

                "nguong_thoi_gian":
                float(
                    self.input_nguong_thoi_gian.text()
                ),

                "nguong_hien_nhan":
                self.cau_hinh["nguong_hien_nhan"],

                "meu_xe_hai_banh":
                float(
                    self.input_meu_xe_hai_banh.text()
                ),

                "meu_oto":
                float(
                    self.input_meu_oto.text()
                ),

                "meu_xe_tai":
                float(
                    self.input_meu_xe_tai.text()
                ),

                "meu_xe_khach":
                float(
                    self.input_meu_xe_khach.text()
                ),

                "mau_xe_hai_banh":
                self.cau_hinh["mau_xe_hai_banh"],

                "mau_oto":
                self.cau_hinh["mau_oto"],

                "mau_xe_tai":
                self.cau_hinh["mau_xe_tai"],

                "mau_xe_khach":
                self.cau_hinh["mau_xe_khach"]
            }

            self.config_manager.LuuCauHinh(
                cau_hinh_moi
            )
            
            self.cau_hinh = cau_hinh_moi

            if self.callback_luu_cau_hinh:
                
                print("GOI CALLBACK")

                self.callback_luu_cau_hinh()

            QMessageBox.information(
                self,
                "Thông Báo",
                "Lưu cấu hình thành công!"
            )

        except Exception as loi:

            QMessageBox.warning(
                self,
                "Lỗi",
                str(loi)
            )
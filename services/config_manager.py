# Đọc file config/settings.json
# Lưu file config/settings.json

import json
import os


class ConfigManager:
    def __init__(self):
        self.duong_dan_cau_hinh = "config/settings.json"

    def DocCauHinh(self):
        """
        Đọc file cấu hình JSON
        """

        if not os.path.exists(self.duong_dan_cau_hinh):
            raise FileNotFoundError(
                f"Không tìm thấy file: {self.duong_dan_cau_hinh}"
            )

        with open(
            self.duong_dan_cau_hinh,
            "r",
            encoding="utf-8"
        ) as file:

            cau_hinh = json.load(file)

        return cau_hinh

    def LuuCauHinh(self, cau_hinh_moi):
        """
        Lưu cấu hình xuống file JSON
        """

        with open(
            self.duong_dan_cau_hinh,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                cau_hinh_moi,
                file,
                indent=4,
                ensure_ascii=False
            )
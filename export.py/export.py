"""
==========================================================
export.py
----------------------------------------------------------
Data export module for the Monte Carlo simulation.
This module provides functions to save simulation results
and statistical analysis into CSV and JSON formats.
Author: Narjes Sadri
==========================================================
"""

# ---------------------------------------------------------
# کتابخانه‌های استاندارد پایتون برای کار با فایل‌ها،
# فرمت‌های داده و زمان
# ---------------------------------------------------------
import csv
import json
import os
from datetime import datetime

class DataExporter:
    """
    Handles exporting simulation data to external files.
    """
    # -----------------------------------------------------
    # سازنده کلاس
    # -----------------------------------------------------
    def __init__(self, output_dir="results"):
        """
        Parameters
        ----------
        output_dir : str
            پوشه‌ای که فایل‌های خروجی در آن ذخیره می‌شوند.
        """
        self.output_dir = output_dir
        
        # بررسی می‌کنیم که آیا پوشه خروجی وجود دارد یا خیر
        # اگر نبود، آن را می‌سازیم تا برنامه خطا ندهد.
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    # =====================================================
    # Generate Filename
    # =====================================================
    def _generate_filename(self, material_name, extension):
        """
        تولید نام فایل یکتا بر اساس نام ماده و زمان دقیق.
        مثال: sim_silicon_20260717_175112.json
        """
        # دریافت زمان فعلی سیستم
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"sim_{material_name}_{timestamp}.{extension}"
        
        # ترکیب مسیر پوشه و نام فایل
        return os.path.join(self.output_dir, filename)

    # =====================================================
    # Export to JSON
    # =====================================================
    def export_to_json(self, data):
        """
        Saves data as a JSON file.
        JSON is excellent for hierarchical data and metadata.
        """
        material_name = data.get("material", "unknown")
        filepath = self._generate_filename(material_name, "json")
        
        # باز کردن فایل در حالت نوشتن (Write)
        with open(filepath, 'w', encoding='utf-8') as json_file:
            # indent=4 باعث می‌شود فایل برای انسان خوانا باشد
            json.dump(data, json_file, indent=4)
            
        print(f"[*] Results successfully saved to JSON: {filepath}")
        return filepath

    # =====================================================
    # Export to CSV
    # =====================================================
    def export_to_csv(self, data):
        """
        Saves data as a CSV file.
        CSV is ideal for importing into Excel, OriginLab, or pandas.
        """
        material_name = data.get("material", "unknown")
        filepath = self._generate_filename(material_name, "csv")
        
        # استخراج کلیدها (ستون‌ها) و مقادیر (ردیف)
        headers = list(data.keys())
        row = list(data.values())
        
        with open(filepath, 'w', newline='', encoding='utf-8') as csv_file:
            writer = csv.writer(csv_file)
            # نوشتن هدرها
            writer.writerow(headers)
            # نوشتن داده‌ها
            writer.writerow(row)
            
        print(f"[*] Results successfully saved to CSV:  {filepath}")
        return filepath
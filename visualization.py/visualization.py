"""
==========================================================
visualization.py
----------------------------------------------------------
Visualization tools for the Monte Carlo simulation.
Generates publication-quality plots comparing:
1. Absorbed vs Transmitted photons
2. Monte Carlo results vs Beer-Lambert law
Author: Narjes Sadri
==========================================================
"""

# ---------------------------------------------------------
# کتابخانه استاندارد رسم نمودار در پایتون
# ---------------------------------------------------------
import matplotlib.pyplot as plt
import os

class Visualizer:
    """
    Handles generation and saving of scientific plots.
    """
    def __init__(self, output_dir="results"):
        self.output_dir = output_dir
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    # =====================================================
    # Plot 1: Absorbed vs Transmitted
    # =====================================================
    def plot_attenuation(self, absorbed_frac, transmitted_frac, material_name):
        """
        نمودار میله‌ای برای نمایش درصد جذب و عبور فوتون‌ها.
        """
        # تنظیم اندازه تصویر (طول 6 و عرض 4 اینچ)
        plt.figure(figsize=(6, 4))
        
        # دسته‌بندی‌ها و مقادیر (تبدیل کسر به درصد)
        categories = ['Absorbed', 'Transmitted']
        values = [absorbed_frac * 100, transmitted_frac * 100]
        
        # رسم نمودار میله‌ای با رنگ‌های علمی و ملایم
        bars = plt.bar(categories, values, color=['#e63946', '#457b9d'], width=0.5)
        
        # اضافه کردن مقادیر عددی روی هر میله
        for bar in bars:
            yval = bar.get_height()
            # نوشتن درصد دقیق روی میله‌ها
            plt.text(bar.get_x() + bar.get_width()/2, yval + 1, 
                     f'{yval:.1f}%', ha='center', va='bottom', fontweight='bold')

        # تنظیمات ظاهری (عناوین و محورها)
        plt.title(f'Photon Attenuation in {material_name}', fontsize=12, fontweight='bold')
        plt.ylabel('Percentage (%)', fontsize=10)
        plt.ylim(0, 110) # بازه محور Y را کمی بیشتر از 100 می‌گیریم تا جا برای متن باشد
        plt.grid(axis='y', linestyle='--', alpha=0.7)

        # ذخیره تصویر با رزولوشن بالا (300 DPI) مناسب برای مقاله
        filepath = os.path.join(self.output_dir, f"{material_name}_attenuation.png")
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close() # بستن محیط رسم برای جلوگیری از تداخل با نمودارهای بعدی
        
        print(f"[*] Attenuation plot saved: {filepath}")

    # =====================================================
    # Plot 2: Monte Carlo vs Analytical
    # =====================================================
    def plot_comparison(self, mc_transmission, analytical_transmission, material_name):
        """
        مقایسه نتیجه مونت‌کارلو با قانون تحلیلی Beer-Lambert
        """
        plt.figure(figsize=(6, 4))
        
        categories = ['Monte Carlo', 'Beer-Lambert']
        values = [mc_transmission * 100, analytical_transmission * 100]
        
        # رنگ‌های متفاوت برای تمایز دو روش
        bars = plt.bar(categories, values, color=['#2a9d8f', '#e9c46a'], width=0.5)
        
        for bar in bars:
            yval = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2, yval + (yval * 0.02), 
                     f'{yval:.3f}%', ha='center', va='bottom', fontweight='bold')

        plt.title(f'Transmission Comparison: {material_name}', fontsize=12, fontweight='bold')
        plt.ylabel('Transmission (%)', fontsize=10)
        
        # محور Y را مقداری داینامیک تنظیم می‌کنیم تا تفاوت‌های ریز دیده شوند
        plt.ylim(0, max(values) * 1.2)
        plt.grid(axis='y', linestyle='--', alpha=0.7)

        filepath = os.path.join(self.output_dir, f"{material_name}_comparison.png")
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"[*] Comparison plot saved: {filepath}")
"""
==========================================================
main.py
----------------------------------------------------------
Entry point for the Monte Carlo photon attenuation project.
This script orchestrates the entire workflow:
1. Setup -> 2. Simulate -> 3. Analyze -> 4. Export -> 5. Plot
Author: Narjes Sadri
==========================================================
"""

from simulation import MonteCarloSimulation
from statistics import Statistics
from export import DataExporter
from visualization import Visualizer

def main():
    # ====================================================
    # 1. تنظیمات اولیه شبیه‌سازی (Configuration)
    # ====================================================
    TARGET_MATERIAL = "silicon"    # ماده هدف
    THICKNESS_CM = 2.0             # ضخامت (سانتی‌متر)
    ENERGY_KEV = 60.0              # انرژی فوتون
    NUM_PHOTONS = 100_000          # تعداد فوتون‌ها (صدهزار)

    # ====================================================
    # 2. اجرای شبیه‌سازی فیزیکی (Simulation)
    # ====================================================
    sim = MonteCarloSimulation(
        material_name=TARGET_MATERIAL,
        thickness=THICKNESS_CM,
        energy=ENERGY_KEV,
        number_of_photons=NUM_PHOTONS
    )
    sim.run()  # حرکت فوتون‌ها و محاسبه برخوردها
    sim.report()

    # ====================================================
    # 3. تحلیل آماری (Statistical Analysis)
    # ====================================================
    stats = Statistics(
        absorbed=sim.absorbed,
        transmitted=sim.transmitted,
        total=sim.number_of_photons,
        analytical=sim.analytical_transmission()
    )
    stats.report()

    # ====================================================
    # 4. آماده‌سازی داده‌ها برای ذخیره (Data Export)
    # ====================================================
    # یک دیکشنری جامع از تمام اطلاعات می‌سازیم
    result_data = {
        "material": sim.material.name,
        "thickness_cm": sim.thickness,
        "energy_kev": sim.energy,
        "total_photons": sim.number_of_photons,
        "absorbed_photons": sim.absorbed,
        "transmitted_photons": sim.transmitted,
        "mc_absorption_fraction": stats.absorption_fraction(),
        "mc_transmission_fraction": stats.transmission_fraction(),
        "analytical_transmission": stats.analytical,
        "standard_error": stats.standard_error(),
        "difference": stats.difference()
    }

    exporter = DataExporter()
    exporter.export_to_csv(result_data)
    exporter.export_to_json(result_data)

    # ====================================================
    # 5. رسم نمودارها (Visualization)
    # ====================================================
    vis = Visualizer()
    
    # رسم نمودار جذب در برابر عبور
    vis.plot_attenuation(
        absorbed_frac=stats.absorption_fraction(),
        transmitted_frac=stats.transmission_fraction(),
        material_name=sim.material.name
    )
    
    # رسم نمودار مقایسه با قانون تحلیلی
    vis.plot_comparison(
        mc_transmission=stats.transmission_fraction(),
        analytical_transmission=stats.analytical,
        material_name=sim.material.name
    )

    print("\n[+] Pipeline completed successfully. Check the 'results' folder.")

# اجرای مستقیم برنامه
if __name__ == "__main__":
    main()
"""
==========================================================
photon.py
----------------------------------------------------------
This module defines the Photon class used in the Monte
Carlo simulation.

Each photon travels through a material until it is either
absorbed or transmitted.

Author: Narjes Sadri
==========================================================
"""

# ---------------------------------------------------------
# برای تولید اعداد تصادفی و استفاده از لگاریتم
# از کتابخانه NumPy استفاده می‌کنیم.
# ---------------------------------------------------------

import numpy as np


class Photon:
    """
    Represents a single photon.

    A photon has:

    - Energy
    - Travel distance
    - Absorption status
    """

    # -----------------------------------------------------
    # سازنده کلاس
    #
    # هنگام ایجاد فوتون فقط انرژی آن را مشخص می‌کنیم.
    # -----------------------------------------------------

    def __init__(self, energy):

        # -------------------------------
        # انرژی فوتون
        #
        # واحد:
        # keV
        # -------------------------------

        self.energy = energy

        # -------------------------------
        # فرض می‌کنیم فوتون در ابتدا زنده است.
        # -------------------------------

        self.alive = True

        # -------------------------------
        # فاصله طی شده
        # -------------------------------

        self.distance = 0.0

        # -------------------------------
        # هنوز جذب نشده است.
        # -------------------------------

        self.absorbed = False

    # =====================================================
    # Sample Free Path
    #
    # این تابع فاصله‌ای را که فوتون قبل از اولین
    # برخورد طی می‌کند محاسبه می‌کند.
    # =====================================================

    def sample_free_path(self, mu):

        """
        Samples the photon free path using
        the exponential distribution.

        Parameters
        ----------
        mu : float
            Linear attenuation coefficient

        Returns
        -------
        float
            Distance traveled before interaction.
        """

        # ------------------------------------------
        # یک عدد تصادفی بین صفر و یک تولید می‌کنیم.
        #
        # این عدد پایه روش Monte Carlo است.
        # ------------------------------------------

        random_number = np.random.random()

        # ------------------------------------------
        # رابطه معکوس توزیع نمایی
        #
        # x = -ln(r)/μ
        #
        # این رابطه از قانون Beer-Lambert
        # استخراج شده است.
        # ------------------------------------------

        free_path = -np.log(random_number) / mu

        return free_path

    # =====================================================
    # Transport Photon
    #
    # تصمیم می‌گیرد فوتون جذب شود یا عبور کند.
    # =====================================================

    def transport(self, thickness, mu):

        """
        Simulate photon transport through a material.

        Parameters
        ----------
        thickness : float
            Material thickness (cm)

        mu : float
            Linear attenuation coefficient

        Returns
        -------
        bool

        True  -> absorbed

        False -> transmitted
        """

        # ------------------------------------------
        # ابتدا فاصله حرکت فوتون را نمونه‌گیری می‌کنیم.
        # ------------------------------------------

        self.distance = self.sample_free_path(mu)

        # ------------------------------------------
        # اگر فاصله حرکت
        # کمتر از ضخامت ماده باشد
        #
        # یعنی قبل از خروج
        # با ماده برخورد کرده است.
        # ------------------------------------------

        if self.distance < thickness:

            self.absorbed = True

            self.alive = False

            return True

        # ------------------------------------------
        # در غیر این صورت
        # فوتون از ماده عبور کرده است.
        # ------------------------------------------

        self.absorbed = False

        return False

    # =====================================================
    # نمایش شیء
    # =====================================================

    def __repr__(self):

        status = "Absorbed"

        if not self.absorbed:

            status = "Transmitted"

        return (

            f"Photon("
            f"Energy={self.energy} keV, "
            f"Distance={self.distance:.3f} cm, "
            f"Status={status})"

        )
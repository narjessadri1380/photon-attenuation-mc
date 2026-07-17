"""
==========================================================
statistics.py
----------------------------------------------------------
Statistical analysis tools for Monte Carlo photon
attenuation simulation.

This module computes:

- Absorption percentage
- Transmission percentage
- Statistical uncertainty
- Standard deviation
- Standard error
- Confidence interval
- Comparison with Beer-Lambert law

Author: Narjes Sadri
==========================================================
"""

# ---------------------------------------------------------
# کتابخانه ریاضی
# ---------------------------------------------------------

import math

import numpy as np


class Statistics:
    """
    Performs statistical analysis of the simulation.
    """

    def __init__(

        self,

        absorbed,

        transmitted,

        total,

        analytical

    ):

        # -------------------------------
        # تعداد فوتون‌های جذب شده
        # -------------------------------

        self.absorbed = absorbed

        # -------------------------------
        # تعداد فوتون‌های عبوری
        # -------------------------------

        self.transmitted = transmitted

        # -------------------------------
        # تعداد کل فوتون‌ها
        # -------------------------------

        self.total = total

        # -------------------------------
        # مقدار تحلیلی Beer-Lambert
        # -------------------------------

        self.analytical = analytical

    # ======================================================
    # Absorption Fraction
    # ======================================================

    def absorption_fraction(self):

        return self.absorbed / self.total

    # ======================================================
    # Transmission Fraction
    # ======================================================

    def transmission_fraction(self):

        return self.transmitted / self.total

    # ======================================================
    # Standard Deviation
    #
    # برای توزیع دوجمله‌ای
    #
    # σ = √(p(1-p))
    # ======================================================

    def standard_deviation(self):

        p = self.transmission_fraction()

        sigma = math.sqrt(

            p *

            (1 - p)

        )

        return sigma

    # ======================================================
    # Standard Error
    #
    # σ / √N
    # ======================================================

    def standard_error(self):

        sigma = self.standard_deviation()

        return sigma / math.sqrt(self.total)

    # ======================================================
    # Confidence Interval
    #
    # 95%
    #
    # ±1.96σ
    # ======================================================

    def confidence_interval(self):

        p = self.transmission_fraction()

        error = 1.96 * self.standard_error()

        return (

            p - error,

            p + error

        )

    # ======================================================
    # Difference with analytical solution
    # ======================================================

    def difference(self):

        mc = self.transmission_fraction()

        return abs(

            mc -

            self.analytical

        )

    # ======================================================
    # Print Report
    # ======================================================

    def report(self):

        print()

        print("=" * 60)

        print("Statistical Analysis")

        print("=" * 60)

        print(

            f"Absorption : "

            f"{self.absorption_fraction()*100:.3f}%"

        )

        print(

            f"Transmission : "

            f"{self.transmission_fraction()*100:.3f}%"

        )

        print()

        print(

            f"Standard deviation : "

            f"{self.standard_deviation():.6f}"

        )

        print(

            f"Standard error : "

            f"{self.standard_error():.6f}"

        )

        low, high = self.confidence_interval()

        print()

        print(

            "95% Confidence Interval"

        )

        print(

            f"[{low:.6f}, {high:.6f}]"

        )

        print()

        print(

            f"Beer-Lambert : "

            f"{self.analytical:.6f}"

        )

        print(

            f"Difference : "

            f"{self.difference():.6f}"

        )

        print("=" * 60)
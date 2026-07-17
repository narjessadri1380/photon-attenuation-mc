"""
==========================================================
simulation.py
----------------------------------------------------------
Main Monte Carlo simulation engine.

This module performs photon transport through a material
using Monte Carlo sampling and compares the results with
the analytical Beer–Lambert law.

Author: Narjes Sadri
==========================================================
"""

# ==========================================================
# Import required modules
# ==========================================================

# تابع نمایی برای محاسبه Beer-Lambert
import numpy as np

# کلاس Photon
from photon import Photon

# دریافت مشخصات ماده
from material import get_material


class MonteCarloSimulation:
    """
    Monte Carlo simulation of photon attenuation.

    Parameters
    ----------
    material_name : str
        Name of material.

    thickness : float
        Thickness of material (cm).

    energy : float
        Photon energy (keV).

    number_of_photons : int
        Number of simulated photons.
    """

    def __init__(

        self,

        material_name,

        thickness,

        energy,

        number_of_photons

    ):

        # ---------------------------------------
        # دریافت شیء ماده
        # ---------------------------------------

        self.material = get_material(material_name)

        # ---------------------------------------
        # ضخامت ماده
        # ---------------------------------------

        self.thickness = thickness

        # ---------------------------------------
        # انرژی فوتون
        # ---------------------------------------

        self.energy = energy

        # ---------------------------------------
        # تعداد فوتون‌ها
        # ---------------------------------------

        self.number_of_photons = number_of_photons

        # ---------------------------------------
        # شمارنده جذب
        # ---------------------------------------

        self.absorbed = 0

        # ---------------------------------------
        # شمارنده عبور
        # ---------------------------------------

        self.transmitted = 0

    # ======================================================
    # Run Simulation
    # ======================================================

    def run(self):

        """
        Executes the Monte Carlo simulation.
        """

        print()

        print("=" * 60)

        print("Starting Monte Carlo Simulation")

        print("=" * 60)

        print(f"Material : {self.material.name}")

        print(f"Thickness : {self.thickness:.2f} cm")

        print(f"Photon Energy : {self.energy} keV")

        print(f"Photons : {self.number_of_photons}")

        print()

        # ------------------------------------------
        # حلقه اصلی Monte Carlo
        # ------------------------------------------

        for i in range(self.number_of_photons):

            # ایجاد یک فوتون جدید

            photon = Photon(self.energy)

            # حمل فوتون داخل ماده

            absorbed = photon.transport(

                self.thickness,

                self.material.mu

            )

            # اگر جذب شد

            if absorbed:

                self.absorbed += 1

            # اگر عبور کرد

            else:

                self.transmitted += 1

        print("Simulation Finished")

        print()

    # ======================================================
    # Analytical Beer-Lambert Law
    # ======================================================

    def analytical_transmission(self):

        """
        Calculates analytical transmission.

        I = I0 exp(-μx)
        """

        transmission = np.exp(

            -self.material.mu * self.thickness

        )

        return transmission

    # ======================================================
    # Print Results
    # ======================================================

    def report(self):

        """
        Prints simulation results.
        """

        print("=" * 60)

        print("Simulation Report")

        print("=" * 60)

        absorption_fraction = (

            self.absorbed /

            self.number_of_photons

        )

        transmission_fraction = (

            self.transmitted /

            self.number_of_photons

        )

        print(f"Absorbed photons : {self.absorbed}")

        print(f"Transmitted photons : {self.transmitted}")

        print()

        print(

            f"Monte Carlo Absorption : "

            f"{absorption_fraction*100:.2f}%"

        )

        print(

            f"Monte Carlo Transmission : "

            f"{transmission_fraction*100:.2f}%"

        )

        analytical = self.analytical_transmission()

        print()

        print(

            f"Beer-Lambert Transmission : "

            f"{analytical*100:.2f}%"

        )

        print("=" * 60)


# ==========================================================
# Example
# ==========================================================

if __name__ == "__main__":

    simulation = MonteCarloSimulation(

        material_name="silicon",

        thickness=5,

        energy=60,

        number_of_photons=100000

    )

    simulation.run()

    simulation.report()
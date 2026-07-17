# Monte Carlo Simulation of Photon Attenuation

This repository contains a Python-based Monte Carlo simulation designed to model photon transport through various materials. The project uses an object-oriented approach to simulate individual photon interactions and compares the stochastic results with the analytical Beer-Lambert law. 

It was developed to study radiation attenuation and validate statistical fluctuations in particle transport.

## Project Structure

```text
photon-attenuation-mc/
├── src/
│   ├── main.py             # Entry point
│   ├── material.py         # Material definitions and properties
│   ├── photon.py           # Photon class and transport logic
│   ├── simulation.py       # Monte Carlo execution loop
│   ├── statistics.py       # Statistical analysis of the results
│   ├── export.py           # Data export (CSV, JSON)
│   └── visualization.py    # Plot generation
└── README.md

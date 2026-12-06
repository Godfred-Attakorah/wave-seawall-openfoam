# Numerical Investigation of Wave–Seawall–Seabed Interaction Using OpenFOAM

2D multiphase CFD simulation of free-surface wave propagation, shoaling, and reflection at a coastal seawall using `interFoam` in OpenFOAM-8, paired with Python post-processing scripts to analyze bed and toe pressure time series and seabed stability criteria.

---

## 1. Project Overview & Objectives
Coastal seawalls alter local wave kinematics and generate concentrated dynamic pressures near the structure toe, increasing susceptibility to scour and pore-water pressure buildup in sandy seabeds. This repository contains the OpenFOAM case setup and Python post-processing workflow used to:
- Simulate 2D air–water free-surface wave propagation, shoaling, and interaction with a seawall using the Volume of Fluid (VOF) solver `interFoam`.
- Monitor pressure time series along the bed and seawall toe (`P0`–`P5`).
- Post-process pressure records in Python (`postProcessing/Python_Post-processing_Script.py`) and evaluate seabed liquefaction/stability criteria (including Bear's gradient criterion, Zen & Yamazaki's criterion, and Qi & Gao, 2018).

---

## 2. Numerical Setup & Software Stack
- **CFD Framework:** OpenFOAM-8 (`blueCFD-Core-2020` / Linux)
- **Solver:** `interFoam` (incompressible, isothermal two-phase VOF solver)
- **Meshing:** `blockMesh` / `snappyHexMesh` (2D configuration)
- **Post-Processing & Visualization:** ParaView and Python (`NumPy`, `Pandas`, `Matplotlib`)

### Probe Coordinates
| Probe | Coordinates (x, z) [m] | Location |
| :--- | :--- | :--- |
| `P0` | `(3.00, 0.05)` | Upstream / offshore bed |
| `P1` | `(5.00, 0.05)` | Mid-flume shoaling zone |
| `P2` | `(6.00, 0.12)` | Near-structure slope transition |
| `P3` | `(6.85, 0.20)` | Lower seawall toe approach |
| `P4` | `(6.95, 0.20)` | Immediate seawall toe |
| `P5` | `(6.99, 0.25)` | Seawall toe / lower face interface |

---

## 3. Repository Structure
```text
├── 0/                                            # Initial and boundary conditions (alpha.water, U, p_rgh, turbulence)
├── constant/                                     # Fluid properties, turbulence settings, and mesh dictionaries
├── system/                                       # Solver controls (controlDict, fvSchemes, fvSolution, setFieldsDict, probes)
├── postProcessing/
│   ├── Python_Post-processing_Script.py          # Python script for pressure post-processing and plotting
│   └── seawallProbes/0/                          # Sample probe outputs (alpha.water, p, p_rgh, U)
├── 3.0011.png                                    # Simulation visualization snapshot
└── 3...0045.png                                  # Simulation visualization snapshot

## How to Run the Case
From the case directory in an OpenFOAM-8 terminal:

```bash
blockMesh
setFields
interFoam > log.interFoam &


To run the Python post-processing script:
python postProcessing/Python_Post-processing_Script.py


Current Status & Ongoing Work
Completed: Baseline 2D flume–seawall case setup, initial interFoam simulation run (0–5 s), seawallProbes extraction, and Python pressure time-series plotting (postProcessing/Python_Post-processing_Script.py).

In Progress:

Refining initial pressure/phase initialization (p_rgh / p and alpha.water) to address the t = 0 startup transient seen at probe P5.

Improving mesh generation (snappyHexMesh), boundary condition setup, and post-processing workflows.

Implementing full seabed pore-water pressure gradient and liquefaction susceptibility calculations in Python.

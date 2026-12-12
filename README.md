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

blockMesh
setFields
interFoam > log.interFoam &


To run the Python post-processing script:
python postProcessing/Python_Post-processing_Script.py


Key Findings
Amplification of Local Dynamic Pressures: The simulations demonstrate that the rigid seawall significantly amplifies the local wave forcing. Offshore (probe P0), the wave pressure variation is relatively moderate at approximately 460 Pa. However, wave reflection at the seawall toe (probe P4) generates a peak total pressure of 2,333 Pa at 
t
=
2.60
t=2.60 s. This represents a local dynamic pressure surge of +1,873 Pa—more than four times the offshore forcing. This intense, localized force slams into the structure's foundation, driving structural instability and scour.

Cyclic Hydraulic Gradients at the Toe: Resolving the horizontal pressure gradient (
∂
p
/
∂
x
∂p/∂x) across the 0.10 m toe bed (from P3 to P4) reveals a highly dynamic forcing environment. The data captures a rapid cyclic reversal in the hydraulic gradient:

Offshore Suction: A maximum offshore gradient of -3,138 Pa/m is observed at 
t
=
1.98
t=1.98 s during the rundown phase. This creates a powerful suction force that pulls sediment outward toward the ocean, initiating scour.

Onshore Stagnation: Less than a quarter of a second later, at 
t
=
2.17
t=2.17 s, the wave impacts the wall. The pressure rapidly reverses, generating a maximum onshore stagnation gradient of +1,573 Pa/m that pushes inward and downward into the seabed.

These cyclic hydraulic gradients provide the quantitative boundary forcing required for one-way coupling with poro-elastic seabed models to evaluate momentary liquefaction and scour initiation.

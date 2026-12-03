# StructuraX – Earthquake-Resistant Structural Analysis and Simulation

## 1. Project Overview

StructuraX is an educational Python-based application designed to simulate and visualize the dynamic response of simplified multi-storey buildings subjected to earthquake ground motion.

The application uses a linear shear-building model and the Newmark-beta average-acceleration numerical integration method to calculate structural response.

It provides interactive visualizations, structural response metrics, modal analysis, building configuration comparisons, and downloadable simulation reports.

**Important:** StructuraX is an educational simulation platform. It is not a certified structural engineering design tool and must not be used to determine the safety of real buildings.

## 2. Project Objectives

- Simulate earthquake-induced building response.
- Calculate floor displacement, velocity, and acceleration.
- Estimate base shear and interstorey drift.
- Calculate natural frequencies and vibration periods.
- Visualize structural response through interactive charts.
- Compare two simplified building configurations.
- Export simulation data and reports.

## 3. Main Features

### Building Modelling
- Configurable number of floors.
- Floor mass configuration.
- Storey stiffness configuration.
- Damping ratio configuration.
- Storey height configuration.

### Earthquake Simulation
- Synthetic ground acceleration generation.
- Configurable simulation duration and time step.
- Newmark-beta numerical integration.
- Floor displacement, velocity, and acceleration calculations.
- Base shear calculation.

### Structural Analysis
- Peak floor displacement.
- Peak floor velocity.
- Peak floor acceleration.
- Interstorey drift.
- Drift ratio.
- Peak base shear.
- Natural frequencies.
- Natural vibration periods.
- Mode shapes.

### Visualization
- Interactive floor displacement graphs.
- Interactive floor acceleration graphs.
- Base shear response graph.
- Natural vibration mode-shape chart.
- Building comparison charts.

### Data Export
- CSV simulation data export.
- TXT simulation report export.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming language |
| NumPy | Numerical computations |
| SciPy | Scientific calculations and eigenvalue analysis |
| Pandas | Data processing |
| Plotly | Interactive visualization |
| Streamlit | Web application interface |
| Pytest | Automated testing |

## 5. Project Structure

```text
StucturaX/
│
├── src/
│   ├── app.py
│   └── structurax/
│       ├── __init__.py
│       ├── building.py
│       ├── simulation.py
│       ├── earthquake.py
│       ├── visualization.py
│       ├── metrics.py
│       ├── comparison.py
│       └── comparison_visualization.py
│
├── tests/
│   ├── test_building.py
│   ├── test_simulation.py
│   ├── test_visualization.py
│   ├── test_metrics.py
│   ├── test_comparison.py
│   └── test_comparison_visualization.py
│
├── data/
│   └── earthquakes/
│
├── outputs/
│
├── docs/
│   └── architecture.md
│
├── README.md
└── requirements.txt
```

## 6. Requirements

- Python 3.12
- Visual Studio Code
- Required Python libraries listed in `requirements.txt`

## 7. Environment Setup

Open the project folder in Visual Studio Code.

### Step 1: Create a Virtual Environment

```powershell
py -3.12 -m venv .venv
```

### Step 2: Activate the Environment

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 8. Running the Application

Open the VS Code terminal in the project root directory and execute:

```powershell
$env:PYTHONPATH = "src"
python -m streamlit run src/app.py
```

Open the following address in your browser:

http://localhost:8501

## 9. Running Automated Tests

Execute the following commands:

```powershell
$env:PYTHONPATH = "src"
python -m pytest -v
```

The current verified test suite contains 16 passing tests.

## 10. Simulation Methodology

StructuraX represents a multi-storey building as a simplified linear shear-building system.

The governing equation of motion is:

Mẍ + Cẋ + Kx = -M r a_g(t)

Where:

- M = Mass matrix
- C = Damping matrix
- K = Stiffness matrix
- x = Relative floor displacement
- a_g(t) = Ground acceleration
- r = Ground-motion influence vector

The Newmark-beta average-acceleration method is used for numerical time integration with:

- β = 0.25
- γ = 0.50

The application also performs modal analysis using the generalized eigenvalue problem:

Kφ = λMφ

## 11. Testing and Verification

The automated test suite covers:

- Building configuration and validation.
- Mass and stiffness matrices.
- Earthquake response simulation.
- Structural response metrics.
- Modal analysis.
- Simulation summary generation.
- Response visualization.
- Building comparison.
- Comparison visualization.

Latest verified complete test run: **16 passed**.

## 12. Data and Output Directories

### data/earthquakes/

This directory is reserved for earthquake ground-motion input datasets.

The current application generates synthetic earthquake signals programmatically. Verified recorded earthquake datasets have not yet been added.

### outputs/

This directory is reserved for generated simulation results, exported CSV files, and TXT reports.

## 13. Future Enhancements

- Support for verified recorded earthquake ground-motion datasets.
- Additional structural response visualization.
- Extended numerical validation.
- More configurable building models.
- Additional comparison experiments.
- Improved reporting and documentation.

## 14. Limitations

- Uses a simplified linear shear-building model.
- Does not currently model nonlinear material behaviour.
- Uses synthetic earthquake input in the current implementation.
- Does not represent every real-world structural characteristic.
- Is not intended for certified structural design or real-building safety evaluation.

## 15. Project Information

**Project Name:** StructuraX – Earthquake-Resistant Structural Analysis and Simulation

**Category:** Scientific Computing / Structural Dynamics Simulation

**Programming Language:** Python

**Interface:** Streamlit

**Purpose:** Educational project and numerical simulation demonstration.
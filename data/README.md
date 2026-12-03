# Earthquake Dataset Documentation

## Dataset Name
Synthetic Ground Motion Dataset

## File
`synthetic_ground_motion.csv`

## Description
This dataset contains artificially generated ground acceleration values used for educational earthquake-response simulations in StructuraX.

It is generated programmatically using the project's synthetic earthquake generator.

## Dataset Columns

| Column | Description | Unit |
|---|---|---|
| time_seconds | Simulation time | Seconds |
| ground_acceleration_m_s2 | Synthetic ground acceleration | m/s² |

## Generation Parameters

- Duration: 20 seconds
- Time step: 0.01 seconds
- Amplitude parameter: 1.5
- Frequency parameter: 2 Hz
- Random seed: 42
- Expected samples: 2,000

## Data Source
Generated using `generate_synthetic_earthquake()` in `src/structurax/earthquake.py`.

This is synthetic data, not recorded earthquake ground motion from a seismic station.

## Purpose
The dataset is used to test and demonstrate the numerical simulation and visualization features of StructuraX.

## Limitation
Synthetic ground motion is intended for educational software testing and does not represent a validated real-world earthquake record.
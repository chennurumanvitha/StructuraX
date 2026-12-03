
import sys
from pathlib import Path

import numpy as np

# Support both a flat checkout and the common src/ package layout.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
for package_root in (PROJECT_ROOT / "src", PROJECT_ROOT):
    if package_root.is_dir():
        sys.path.insert(0, str(package_root))

from structurax.building import Building  # type: ignore[reportMissingImports]
from structurax.earthquake import generate_synthetic_earthquake  # type: ignore[reportMissingImports]
from structurax.simulation import run_simulation  # type: ignore[reportMissingImports]
from structurax.metrics import (  # type: ignore[reportMissingImports]
    calculate_structural_metrics,
    calculate_modal_properties,
    generate_response_summary
)


def create_test_building():
    return Building(
        masses=[10000, 10000, 10000],
        storey_stiffness=[
            20_000_000,
            18_000_000,
            16_000_000
        ]
    )


def test_structural_metrics():

    building = create_test_building()

    _, ground_acceleration = generate_synthetic_earthquake(
        duration=5,
        dt=0.01
    )

    result = run_simulation(
        building,
        ground_acceleration,
        dt=0.01
    )

    metrics = calculate_structural_metrics(
        building,
        result
    )

    assert len(metrics["peak_floor_displacement_m"]) == 3
    assert len(metrics["peak_floor_velocity_m_s"]) == 3
    assert len(metrics["peak_floor_acceleration_m_s2"]) == 3
    assert len(metrics["peak_interstorey_drift_m"]) == 3
    assert len(metrics["peak_drift_ratio"]) == 3

    assert metrics["peak_base_shear_n"] >= 0
    assert np.all(metrics["peak_drift_ratio"] >= 0)
    assert np.all(
        np.isfinite(metrics["peak_floor_displacement_m"])
    )


def test_modal_properties():

    building = create_test_building()

    modal_results = calculate_modal_properties(building)

    frequencies = modal_results["natural_frequencies_hz"]
    periods = modal_results["natural_periods_s"]
    mode_shapes = modal_results["mode_shapes"]

    assert len(frequencies) == 3
    assert len(periods) == 3
    assert np.all(frequencies > 0)
    assert np.all(periods > 0)
    assert mode_shapes.shape == (3, 3)
    assert np.all(np.isfinite(mode_shapes))

    assert np.allclose(periods, 1.0 / frequencies)


def test_response_summary():

    building = create_test_building()

    _, ground_acceleration = generate_synthetic_earthquake(
        duration=5,
        dt=0.01
    )

    result = run_simulation(
        building,
        ground_acceleration,
        dt=0.01
    )

    metrics = calculate_structural_metrics(
        building,
        result
    )

    modal_results = calculate_modal_properties(building)

    summary = generate_response_summary(
        building,
        metrics,
        modal_results
    )

    assert isinstance(summary, str)
    assert "STRUCTURAX - SIMULATION SUMMARY" in summary
    assert "BUILDING INFORMATION" in summary
    assert "EARTHQUAKE RESPONSE" in summary
    assert "MODAL ANALYSIS" in summary
    assert "MODEL LIMITATIONS" in summary
    assert "Fundamental natural frequency" in summary


import sys
from pathlib import Path

import numpy as np
import pytest
import plotly.graph_objects as go

# Make the project root importable when pytest is run from the tests directory.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from structurax.building import Building  # pyright: ignore[reportMissingImports]
from structurax.earthquake import generate_synthetic_earthquake  # pyright: ignore[reportMissingImports]
from structurax.comparison import compare_buildings  # pyright: ignore[reportMissingImports]


def create_building(stiffness):
    return Building(
        masses=[10000, 10000, 10000],
        storey_stiffness=stiffness,
        damping_ratio=0.05
    )


def test_compare_buildings():
    building_a = create_building([
        20_000_000, 18_000_000, 16_000_000
    ])

    building_b = create_building([
        25_000_000, 22_000_000, 20_000_000
    ])

    _, ground_acceleration = generate_synthetic_earthquake(
        duration=5,
        dt=0.01
    )

    comparison = compare_buildings(
        building_a,
        building_b,
        ground_acceleration,
        0.01
    )

    assert "building_a" in comparison
    assert "building_b" in comparison

    assert (
        comparison["building_a"]["result"].displacement.shape
        == comparison["building_b"]["result"].displacement.shape
    )

    assert comparison["building_a"]["metrics"]["peak_base_shear_n"] >= 0
    assert comparison["building_b"]["metrics"]["peak_base_shear_n"] >= 0


def test_comparison_rejects_different_floor_counts():
    building_a = create_building([
        20_000_000, 18_000_000, 16_000_000
    ])

    building_b = Building(
        masses=[10000, 10000],
        storey_stiffness=[20_000_000, 18_000_000]
    )

    _, ground_acceleration = generate_synthetic_earthquake(
        duration=5,
        dt=0.01
    )

    with pytest.raises(ValueError):
        compare_buildings(
            building_a,
            building_b,
            ground_acceleration,
            0.01
        )


def test_comparison_results_are_finite():
    building_a = create_building([
        20_000_000, 18_000_000, 16_000_000
    ])

    building_b = create_building([
        25_000_000, 22_000_000, 20_000_000
    ])

    _, ground_acceleration = generate_synthetic_earthquake(
        duration=5,
        dt=0.01
    )

    comparison = compare_buildings(
        building_a,
        building_b,
        ground_acceleration,
        0.01
    )

    for name in ("building_a", "building_b"):
        metrics = comparison[name]["metrics"]

        assert np.all(
            np.isfinite(metrics["peak_floor_displacement_m"])
        )

        assert np.all(
            np.isfinite(metrics["peak_floor_acceleration_m_s2"])
        )

        assert np.isfinite(metrics["peak_base_shear_n"])


import numpy as np
import pytest
import sys
from pathlib import Path

# Support both a flat package layout and the common ``src`` layout.
project_root = Path(__file__).resolve().parents[1]
for package_path in (project_root / "src", project_root):
    if str(package_path) not in sys.path:
        sys.path.insert(0, str(package_path))

from structurax.building import Building  # pyright: ignore[reportMissingImports]


def test_building_floor_count():
    building = Building(
        masses=[10000, 10000, 10000],
        storey_stiffness=[20000000, 18000000, 16000000]
    )

    assert building.num_floors == 3


def test_total_mass():
    building = Building(
        masses=[10000, 12000, 15000],
        storey_stiffness=[20000000, 18000000, 16000000]
    )

    assert building.total_mass == 37000


def test_mass_matrix():
    building = Building(
        masses=[10000, 12000],
        storey_stiffness=[20000000, 18000000]
    )

    expected = np.diag([10000, 12000])

    np.testing.assert_array_equal(
        building.mass_matrix,
        expected
    )


def test_stiffness_matrix():
    building = Building(
        masses=[10000, 12000],
        storey_stiffness=[20000000, 18000000]
    )

    expected = np.array([
        [38000000, -18000000],
        [-18000000, 18000000]
    ])

    np.testing.assert_array_equal(
        building.stiffness_matrix,
        expected
    )


def test_invalid_mass():
    with pytest.raises(ValueError):
        Building(
            masses=[10000, -5000],
            storey_stiffness=[20000000, 18000000]
        )


def test_invalid_stiffness():
    with pytest.raises(ValueError):
        Building(
            masses=[10000, 12000],
            storey_stiffness=[20000000, 0]
        )

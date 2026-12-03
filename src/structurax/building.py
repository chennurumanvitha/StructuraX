
from dataclasses import dataclass
import numpy as np


@dataclass
class Building:
    """
    Simplified shear-building model.

    Each floor has one horizontal degree of freedom.
    This is an educational structural dynamics model,
    not a certified building-design tool.
    """

    masses: list[float]
    storey_stiffness: list[float]
    damping_ratio: float = 0.05
    storey_heights: list[float] | None = None

    def __post_init__(self):
        self.masses = np.asarray(self.masses, dtype=float)
        self.storey_stiffness = np.asarray(
            self.storey_stiffness, dtype=float
        )

        self.num_floors = len(self.masses)

        if self.num_floors == 0:
            raise ValueError("A building must have at least one floor.")

        if len(self.storey_stiffness) != self.num_floors:
            raise ValueError(
                "Provide one stiffness value for each floor."
            )

        if np.any(self.masses <= 0):
            raise ValueError("Floor masses must be positive.")

        if np.any(self.storey_stiffness <= 0):
            raise ValueError("Storey stiffness must be positive.")

        if not 0 <= self.damping_ratio < 1:
            raise ValueError("Damping ratio must be between 0 and 1.")

        if self.storey_heights is None:
            self.storey_heights = [3.0] * self.num_floors

        if len(self.storey_heights) != self.num_floors:
            raise ValueError("Provide one height for each floor.")

        if any(height <= 0 for height in self.storey_heights):
            raise ValueError("Storey heights must be positive.")

    @property
    def mass_matrix(self):
        return np.diag(self.masses)

    @property
    def stiffness_matrix(self):
        n = self.num_floors
        matrix = np.zeros((n, n))

        for i, stiffness in enumerate(self.storey_stiffness):
            matrix[i, i] += stiffness

            if i > 0:
                matrix[i - 1, i - 1] += stiffness
                matrix[i, i - 1] -= stiffness
                matrix[i - 1, i] -= stiffness

        return matrix

    @property
    def total_mass(self):
        return float(np.sum(self.masses))

    @property
    def total_height(self):
        return float(np.sum(self.storey_heights))

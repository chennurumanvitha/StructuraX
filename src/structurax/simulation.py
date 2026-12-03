
from dataclasses import dataclass

import numpy as np
from scipy.linalg import eigh, solve

from structurax.building import Building


@dataclass
class SimulationResult:
    time: np.ndarray
    displacement: np.ndarray
    velocity: np.ndarray
    acceleration: np.ndarray
    base_shear: np.ndarray


def calculate_damping_matrix(building: Building) -> np.ndarray:
    """Create a Rayleigh damping matrix."""

    M = building.mass_matrix
    K = building.stiffness_matrix
    zeta = building.damping_ratio

    eigenvalues, _ = eigh(K, M)
    frequencies = np.sqrt(np.maximum(eigenvalues, 0))

    if np.any(frequencies <= 0):
        raise ValueError("Building has an invalid natural frequency.")

    if building.num_floors == 1:
        return 2 * zeta * np.sqrt(M @ K)

    w1, w2 = frequencies[:2]

    coefficients = np.linalg.solve(
        np.array([
            [1 / (2 * w1), w1 / 2],
            [1 / (2 * w2), w2 / 2]
        ]),
        np.array([zeta, zeta])
    )

    alpha, beta = coefficients

    return alpha * M + beta * K


def run_simulation(
    building: Building,
    ground_acceleration: np.ndarray,
    dt: float
) -> SimulationResult:
    """
    Run a linear earthquake-response simulation using
    Newmark-beta average-acceleration integration.

    Ground acceleration must be in m/s^2.
    """

    if dt <= 0:
        raise ValueError("Time step must be positive.")

    ag = np.asarray(ground_acceleration, dtype=float)

    if ag.ndim != 1 or len(ag) < 2:
        raise ValueError("Ground acceleration must be a 1D array with at least 2 samples.")

    if not np.all(np.isfinite(ag)):
        raise ValueError("Ground acceleration contains invalid values.")

    M = building.mass_matrix
    K = building.stiffness_matrix
    C = calculate_damping_matrix(building)

    n = building.num_floors
    steps = len(ag)

    beta = 0.25
    gamma = 0.50

    a0 = 1 / (beta * dt**2)
    a1 = gamma / (beta * dt)
    a2 = 1 / (beta * dt)
    a3 = 1 / (2 * beta) - 1
    a4 = gamma / beta - 1
    a5 = dt * (gamma / (2 * beta) - 1)

    displacement = np.zeros((steps, n))
    velocity = np.zeros((steps, n))
    acceleration = np.zeros((steps, n))

    influence = np.ones(n)

    force = np.array([
        -M @ influence * ground_value
        for ground_value in ag
    ])

    acceleration[0] = solve(
        M,
        force[0] - C @ velocity[0] - K @ displacement[0]
    )

    effective_stiffness = K + a0 * M + a1 * C

    for i in range(steps - 1):

        effective_force = (
            force[i + 1]
            + M @ (
                a0 * displacement[i]
                + a2 * velocity[i]
                + a3 * acceleration[i]
            )
            + C @ (
                a1 * displacement[i]
                + a4 * velocity[i]
                + a5 * acceleration[i]
            )
        )

        displacement[i + 1] = solve(
            effective_stiffness,
            effective_force
        )

        acceleration[i + 1] = (
            a0 * (displacement[i + 1] - displacement[i])
            - a2 * velocity[i]
            - a3 * acceleration[i]
        )

        velocity[i + 1] = (
            velocity[i]
            + dt * (
                (1 - gamma) * acceleration[i]
                + gamma * acceleration[i + 1]
            )
        )

    time = np.arange(steps) * dt

    restoring_force = displacement @ K.T
    base_shear = np.sum(restoring_force, axis=1)

    return SimulationResult(
        time=time,
        displacement=displacement,
        velocity=velocity,
        acceleration=acceleration,
        base_shear=base_shear
    )

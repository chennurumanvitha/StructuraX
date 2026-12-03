
import numpy as np


def generate_synthetic_earthquake(
    duration: float = 20.0,
    dt: float = 0.01,
    amplitude: float = 1.5,
    frequency: float = 2.0,
    decay: float = 0.15,
    seed: int = 42
):
    """
    Generate a synthetic acceleration signal for
    educational simulation and software testing.

    Acceleration unit: m/s^2
    """

    if duration <= 0 or dt <= 0:
        raise ValueError("Duration and time step must be positive.")

    if amplitude < 0 or frequency <= 0 or decay < 0:
        raise ValueError("Invalid earthquake signal parameters.")

    time = np.arange(0, duration, dt)

    envelope = 1 - np.exp(-2 * time)
    decay_envelope = np.exp(-decay * time)

    main_motion = (
        np.sin(2 * np.pi * frequency * time)
        + 0.35 * np.sin(2 * np.pi * frequency * 1.7 * time)
    )

    rng = np.random.default_rng(seed)
    noise = rng.normal(0, 0.12, len(time))

    acceleration = (
        amplitude
        * envelope
        * decay_envelope
        * (main_motion + noise)
    )

    return time, acceleration


def calculate_peak_ground_acceleration(
    ground_acceleration: np.ndarray
) -> float:
    """Calculate peak absolute ground acceleration."""

    acceleration = np.asarray(ground_acceleration, dtype=float)

    if acceleration.size == 0:
        raise ValueError("Acceleration signal cannot be empty.")

    if not np.all(np.isfinite(acceleration)):
        raise ValueError("Acceleration contains invalid values.")

    return float(np.max(np.abs(acceleration)))

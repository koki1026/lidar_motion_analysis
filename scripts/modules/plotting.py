import matplotlib.pyplot as plt
from pathlib import Path
import numpy as np

def save_plots(times, positions, velocities, out_dir, prefix="lidar"):
    """
    Save 2D trajectory and velocity plots.
    times: (N,)
    positions: (N, 2) [x, y]
    velocities: (N, 2) [vx, vy]
    """
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    # 1. 2D Trajectory (XY)
    plt.figure()
    plt.plot(positions[:, 0], positions[:, 1], '.-', label='Trajectory', alpha=0.5)
    plt.xlabel("X [m]")
    plt.ylabel("Y [m]")
    plt.axis("equal")
    plt.grid(True)
    plt.legend()
    plt.title("Object Trajectory (2D)")
    plt.savefig(out_dir / f"{prefix}_trajectory.png", dpi=150)
    plt.close()

    # 2. X, Y vs Time
    plt.figure()
    plt.plot(times, positions[:, 0], label="X")
    plt.plot(times, positions[:, 1], label="Y")
    plt.xlabel("Time [s]")
    plt.ylabel("Position [m]")
    plt.grid(True)
    plt.legend()
    plt.title("Position Time Series")
    plt.savefig(out_dir / f"{prefix}_position_time.png", dpi=150)
    plt.close()

    # 3. Vx, Vy vs Time
    speed = np.hypot(velocities[:, 0], velocities[:, 1])
    plt.figure()
    plt.plot(times, velocities[:, 0], label="Vx")
    plt.plot(times, velocities[:, 1], label="Vy")
    plt.plot(times, speed, '--', label="Speed", alpha=0.7)
    plt.xlabel("Time [s]")
    plt.ylabel("Velocity [m/s]")
    plt.grid(True)
    plt.legend()
    plt.title("Velocity Time Series")
    plt.savefig(out_dir / f"{prefix}_velocity_time.png", dpi=150)
    plt.close()

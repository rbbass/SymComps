"""Animate the symmetrical components of a three-phase voltage set.

The phase voltages Va, Vb, Vc are swept linearly from a start set to a stop
set. At each step the phase-'a' sequence components (V0, V1, V2) are computed
and all phasors are drawn on a polar plot.
"""

import matplotlib.pyplot as plt
import numpy as np

# Rotation operator a = 1/120 deg
a = np.exp(2j * np.pi / 3)

# Symmetrical-components transformation: Vabc = A @ V012
A = np.array([[1, 1, 1],
              [1, a**2, a],
              [1, a, a**2]])
A_INV = np.linalg.inv(A)

V_START = np.array([480.0, 480.0, 480.0])      # RMS |Va|, |Vb|, |Vc|
THETA_START = np.array([0.0, 240.0, 120.0])    # degrees; zero sequence arises if sum != 0

V_STOP = np.array([481.0, 190.0, 120.0])       # start and stop values cannot be equal
THETA_STOP = np.array([30.0, 245.0, 105.0])

STEPS = 60
R_MAX = 480          # fixed radial limit so the axes don't rescale
PAUSE_S = 0.25

PHASE_COLORS = ("k", "r", "b")   # a, b, c


def sequence_components(v_mags, theta_deg):
    """Return (Vabc, V012) where V012 rows are zero/pos/neg sequence and
    columns are phases a, b, c."""
    vabc = v_mags * np.exp(1j * np.deg2rad(theta_deg))
    v0, v1, v2 = A_INV @ vabc
    v012 = np.array([[v0, v0, v0],
                     [v1, v1 * a**2, v1 * a],
                     [v2, v2 * a, v2 * a**2]])
    return vabc, v012


def draw_phasor(ax, z, style):
    """Draw a phasor from the origin to complex value z."""
    # Round before taking the angle (as the original did) so near-zero
    # phasors don't produce noisy angles.
    ang = np.angle(np.round(z.real) + 1j * np.round(z.imag))
    ax.plot([0, ang], [0, abs(z)], style)


def draw_frame(ax, vabc, v012):
    ax.clear()
    ax.set_rmax(R_MAX)
    ax.set_rlim(0, R_MAX)

    for z, c in zip(vabc, PHASE_COLORS):
        ax.plot([0, np.angle(z)], [0, abs(z)], c + "d-")       # Va, Vb, Vc

    draw_phasor(ax, v012[0, 0], "go-")                          # V0 (b, c identical)

    for z, c in zip(v012[1], PHASE_COLORS):
        draw_phasor(ax, z, c + "+:")                            # V1 a, b, c

    for z, c in zip(v012[2], PHASE_COLORS):
        draw_phasor(ax, z, c + "p-.")                           # V2 a, b, c


def main():
    v_steps = np.linspace(V_START, V_STOP, STEPS)          # shape (STEPS, 3)
    theta_steps = np.linspace(THETA_START, THETA_STOP, STEPS)

    fig = plt.figure()
    ax = fig.add_subplot(projection="polar")

    for v_mags, theta in zip(v_steps, theta_steps):
        if not plt.fignum_exists(fig.number):
            break
        vabc, v012 = sequence_components(v_mags, theta)
        draw_frame(ax, vabc, v012)
        plt.pause(PAUSE_S)

    plt.show()


if __name__ == "__main__":
    main()

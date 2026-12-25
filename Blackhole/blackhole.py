
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle

# ==========================================
# AYUSHARP BLACK HOLE SIMULATOR
# ==========================================

# Simulation parameters
G = 1.0
M = 1.0

# In these normalized units, c = 1
# Schwarzschild radius = 2GM/c² = 2
EVENT_HORIZON = 2.0

PARTICLE_COUNT = 700
TIME_STEP = 0.04
DRAG = 0.003

rng = np.random.default_rng(42)

# ==========================================
# INITIALIZE PARTICLES
# ==========================================

radius = rng.uniform(7, 22, PARTICLE_COUNT)
angle = rng.uniform(0, 2 * np.pi, PARTICLE_COUNT)

x = radius * np.cos(angle)
y = radius * np.sin(angle)

# Approximate circular orbital velocity
orbital_speed = np.sqrt(G * M / radius)

# Give particles a small inward velocity
radial_speed = -rng.uniform(0.03, 0.10, PARTICLE_COUNT)

vx = (
    -orbital_speed * np.sin(angle)
    + radial_speed * np.cos(angle)
)

vy = (
    orbital_speed * np.cos(angle)
    + radial_speed * np.sin(angle)
)


# ==========================================
# GRAVITATIONAL ACCELERATION
# ==========================================

def acceleration(x, y):
    r_squared = x**2 + y**2 + 0.25

    factor = -G * M / (r_squared ** 1.5)

    ax = factor * x
    ay = factor * y

    return ax, ay


# ==========================================
# VISUALIZATION
# ==========================================

plt.style.use("dark_background")

fig, ax = plt.subplots(figsize=(10, 10))

fig.patch.set_facecolor("#050505")
ax.set_facecolor("#050505")

ax.set_xlim(-25, 25)
ax.set_ylim(-25, 25)

ax.set_aspect("equal")

ax.set_title(
    "AYUSHARP BLACK HOLE SIMULATION",
    color="white",
    fontsize=16,
    pad=20
)

ax.set_xlabel("X Position")
ax.set_ylabel("Y Position")

ax.grid(alpha=0.12)

# Background stars
stars_x = rng.uniform(-25, 25, 180)
stars_y = rng.uniform(-25, 25, 180)

ax.scatter(
    stars_x,
    stars_y,
    s=2,
    color="white",
    alpha=0.35
)

# Black hole
black_hole = Circle(
    (0, 0),
    EVENT_HORIZON,
    color="black",
    ec="#ff4b00",
    linewidth=2,
    zorder=10
)

ax.add_patch(black_hole)

# Particle visualization
particles = ax.scatter(
    x,
    y,
    c=radius,
    cmap="inferno",
    s=8,
    alpha=0.9,
    vmin=EVENT_HORIZON,
    vmax=22
)

# Event horizon indicator
horizon_text = ax.text(
    0,
    -3,
    "EVENT HORIZON",
    color="#ff7043",
    fontsize=7,
    ha="center"
)

# Status information
status = ax.text(
    -24,
    23,
    "",
    color="white",
    fontsize=10
)


# ==========================================
# ANIMATION ENGINE
# ==========================================

def update(frame):

    global x, y, vx, vy

    # Current gravitational acceleration
    ax1, ay1 = acceleration(x, y)

    # Velocity Verlet integration
    vx += 0.5 * ax1 * TIME_STEP
    vy += 0.5 * ay1 * TIME_STEP

    x += vx * TIME_STEP
    y += vy * TIME_STEP

    # Identify particles crossing the event horizon
    distance = np.sqrt(x**2 + y**2)

    alive = distance > EVENT_HORIZON

    x = x[alive]
    y = y[alive]
    vx = vx[alive]
    vy = vy[alive]

    # Calculate new acceleration
    ax2, ay2 = acceleration(x, y)

    vx += 0.5 * ax2 * TIME_STEP
    vy += 0.5 * ay2 * TIME_STEP

    # Simplified angular momentum / energy loss model
    vx *= (1 - DRAG * TIME_STEP)
    vy *= (1 - DRAG * TIME_STEP)

    # Update particle colors and positions
    distance = np.sqrt(x**2 + y**2)

    particles.set_offsets(np.column_stack((x, y)))
    particles.set_array(distance)

    # Update simulation information
    status.set_text(
        f"TIME STEP: {frame}    "
        f"PARTICLES REMAINING: {len(x)}"
    )

    return particles, status


# ==========================================
# START SIMULATION
# ==========================================

animation = FuncAnimation(
    fig,
    update,
    frames=1200,
    interval=20,
    blit=True,
    repeat=False
)

plt.tight_layout()
plt.show()

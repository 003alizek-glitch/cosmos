"""Game configuration constants."""

# Display Settings
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720
WINDOW_TITLE = "Space Explorer"
FOV = 60

# Spaceship Physics
SHIP_ACCELERATION = 50.0
SHIP_BOOST_MULTIPLIER = 3.0
SHIP_MAX_SPEED = 500.0
SHIP_MAX_BOOST_SPEED = 1000.0
SHIP_BRAKE_FORCE = 100.0
SHIP_ROTATION_SPEED = 90.0
SHIP_SPAWN_POS = (500, -100, 0)

# Camera Settings
CAMERA_OFFSET = (-20, 0, 5)
CAMERA_LERP_SPEED = 0.1

# Solar System
SUN_RADIUS = 50
SUN_COLOR = (1.0, 0.9, 0.5)

PLANETS = [
    {
        "name": "Mercury",
        "orbit_radius": 200,
        "radius": 8,
        "color": (0.5, 0.5, 0.5),
    },
    {
        "name": "Venus",
        "orbit_radius": 350,
        "radius": 12,
        "color": (0.9, 0.7, 0.3),
    },
    {
        "name": "Earth",
        "orbit_radius": 500,
        "radius": 13,
        "color": (0.2, 0.5, 0.8),
    },
    {
        "name": "Mars",
        "orbit_radius": 700,
        "radius": 10,
        "color": (0.8, 0.3, 0.2),
    },
    {
        "name": "Jupiter",
        "orbit_radius": 1200,
        "radius": 35,
        "color": (0.9, 0.6, 0.4),
    },
]

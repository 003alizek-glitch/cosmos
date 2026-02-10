"""Game UI - HUD display."""

from direct.gui.OnscreenText import OnscreenText
from panda3d.core import TextNode


class GameUI:
    """Heads-up display showing game information."""

    def __init__(self, spaceship, solar_system):
        self.spaceship = spaceship
        self.solar_system = solar_system

        self.help_visible = True

        # Create HUD elements
        self.create_hud()

    def create_hud(self):
        """Create all HUD text elements."""
        # Speed display (top-left)
        self.speed_text = OnscreenText(
            text="Speed: 0",
            pos=(-1.3, 0.9),
            scale=0.05,
            fg=(0.8, 0.8, 1, 1),
            align=TextNode.ALeft,
            mayChange=True,
        )

        # Position display
        self.position_text = OnscreenText(
            text="Position: (0, 0, 0)",
            pos=(-1.3, 0.83),
            scale=0.05,
            fg=(0.8, 0.8, 1, 1),
            align=TextNode.ALeft,
            mayChange=True,
        )

        # Heading display
        self.heading_text = OnscreenText(
            text="Heading: 0",
            pos=(-1.3, 0.76),
            scale=0.05,
            fg=(0.8, 0.8, 1, 1),
            align=TextNode.ALeft,
            mayChange=True,
        )

        # Nearest planet (top-right)
        self.planet_text = OnscreenText(
            text="Nearest: None",
            pos=(1.3, 0.9),
            scale=0.05,
            fg=(1, 0.9, 0.5, 1),
            align=TextNode.ARight,
            mayChange=True,
        )

        self.distance_text = OnscreenText(
            text="Distance: 0",
            pos=(1.3, 0.83),
            scale=0.05,
            fg=(1, 0.9, 0.5, 1),
            align=TextNode.ARight,
            mayChange=True,
        )

        # Control hints (bottom)
        self.help_text = OnscreenText(
            text="W/S: Thrust | A/D: Yaw | Q/E: Roll | Arrows: Pitch | Space: Boost | Shift: Brake | H: Toggle Help | Esc: Quit",
            pos=(0, -0.9),
            scale=0.04,
            fg=(0.6, 0.6, 0.7, 1),
            align=TextNode.ACenter,
            mayChange=True,
        )

        # Title
        self.title_text = OnscreenText(
            text="SPACE EXPLORER",
            pos=(0, 0.95),
            scale=0.07,
            fg=(0.5, 0.7, 1, 1),
            align=TextNode.ACenter,
        )

    def update(self):
        """Update HUD with current game state."""
        # Update speed
        speed = self.spaceship.get_speed()
        self.speed_text.setText(f"Speed: {speed:.1f} m/s")

        # Update position
        pos = self.spaceship.get_position()
        self.position_text.setText(f"Position: ({pos.x:.0f}, {pos.y:.0f}, {pos.z:.0f})")

        # Update heading
        heading = self.spaceship.get_heading()
        self.heading_text.setText(f"Heading: {heading:.0f} deg")

        # Update nearest planet
        nearest, distance = self.solar_system.get_nearest_planet(pos)
        if nearest:
            self.planet_text.setText(f"Nearest: {nearest.name}")
            self.distance_text.setText(f"Distance: {distance:.0f}")

    def toggle_help(self):
        """Toggle help text visibility."""
        self.help_visible = not self.help_visible
        if self.help_visible:
            self.help_text.show()
        else:
            self.help_text.hide()

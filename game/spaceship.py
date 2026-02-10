"""Spaceship entity with physics-based movement."""

from panda3d.core import Vec3, Vec4

import config
from game.geometry import make_cone


class Spaceship:
    """Player-controlled spaceship with 6-DOF movement."""

    def __init__(self, render):
        self.render = render

        # Physics state
        self.velocity = Vec3(0, 0, 0)
        self.position = Vec3(*config.SHIP_SPAWN_POS)

        # Create spaceship model
        self.node = self.create_ship_model()
        self.node.setPos(self.position)
        self.node.reparentTo(self.render)

        # Look toward sun initially
        self.node.lookAt(0, 0, 0)

    def create_ship_model(self):
        """Create a simple cone/arrow shaped spaceship."""
        # Create parent node for proper orientation
        ship_parent = self.render.attachNewNode("spaceship")

        # Create cone pointing in +Y direction
        ship = make_cone("ship_model", radius=2, height=6, color=(0.7, 0.7, 0.8, 1))
        ship.reparentTo(ship_parent)

        # Rotate so cone points forward (along +Y in parent's frame)
        ship.setP(-90)

        return ship_parent

    def update(self, dt, keys):
        """Update spaceship physics and position."""
        # Get current orientation
        forward = self.node.getQuat().getForward()
        up = self.node.getQuat().getUp()
        right = self.node.getQuat().getRight()

        # Calculate acceleration
        acceleration = Vec3(0, 0, 0)
        accel_magnitude = config.SHIP_ACCELERATION

        if keys["boost"]:
            accel_magnitude *= config.SHIP_BOOST_MULTIPLIER

        if keys["forward"]:
            acceleration += forward * accel_magnitude
        if keys["backward"]:
            acceleration -= forward * accel_magnitude

        # Apply acceleration to velocity
        self.velocity += acceleration * dt

        # Apply brake
        if keys["brake"]:
            brake_factor = 1.0 - (config.SHIP_BRAKE_FORCE * dt / max(self.velocity.length(), 1))
            brake_factor = max(0, brake_factor)
            self.velocity *= brake_factor

        # Clamp velocity
        max_speed = config.SHIP_MAX_BOOST_SPEED if keys["boost"] else config.SHIP_MAX_SPEED
        speed = self.velocity.length()
        if speed > max_speed:
            self.velocity = self.velocity.normalized() * max_speed

        # Update position
        self.position += self.velocity * dt
        self.node.setPos(self.position)

        # Handle rotation
        rotation_speed = config.SHIP_ROTATION_SPEED * dt

        if keys["yaw_left"]:
            self.node.setH(self.node.getH() + rotation_speed)
        if keys["yaw_right"]:
            self.node.setH(self.node.getH() - rotation_speed)

        if keys["pitch_up"]:
            self.node.setP(self.node.getP() + rotation_speed)
        if keys["pitch_down"]:
            self.node.setP(self.node.getP() - rotation_speed)

        if keys["roll_left"]:
            self.node.setR(self.node.getR() - rotation_speed)
        if keys["roll_right"]:
            self.node.setR(self.node.getR() + rotation_speed)

    def get_position(self):
        """Get current position."""
        return self.position

    def get_speed(self):
        """Get current speed (velocity magnitude)."""
        return self.velocity.length()

    def get_heading(self):
        """Get current heading angle."""
        return self.node.getH()

    def get_node(self):
        """Get the spaceship node."""
        return self.node

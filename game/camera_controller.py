"""Camera controller for third-person chase camera."""

from panda3d.core import Vec3

import config


class CameraController:
    """Third-person camera that follows the spaceship."""

    def __init__(self, camera, spaceship):
        self.camera = camera
        self.spaceship = spaceship

        # Camera offset in ship's local space
        self.offset = Vec3(*config.CAMERA_OFFSET)
        self.lerp_speed = config.CAMERA_LERP_SPEED

        # Initialize camera position
        self.update_immediate()

    def update_immediate(self):
        """Immediately snap camera to target position."""
        target_pos = self.get_target_position()
        self.camera.setPos(target_pos)
        self.camera.lookAt(self.spaceship.get_node())

    def get_target_position(self):
        """Calculate the ideal camera position."""
        ship_node = self.spaceship.get_node()

        # Get ship's orientation vectors
        forward = ship_node.getQuat().getForward()
        up = ship_node.getQuat().getUp()
        right = ship_node.getQuat().getRight()

        # Calculate camera position relative to ship
        ship_pos = self.spaceship.get_position()
        target_pos = (
            ship_pos
            + forward * self.offset.getX()
            + right * self.offset.getY()
            + up * self.offset.getZ()
        )

        return target_pos

    def update(self, dt):
        """Update camera position with smooth interpolation."""
        target_pos = self.get_target_position()
        current_pos = self.camera.getPos()

        # Lerp toward target position
        lerp_factor = min(1.0, self.lerp_speed * dt * 60)
        new_pos = current_pos + (target_pos - current_pos) * lerp_factor

        self.camera.setPos(new_pos)
        self.camera.lookAt(self.spaceship.get_node())

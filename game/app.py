"""Main game application."""

from direct.showbase.ShowBase import ShowBase
from panda3d.core import WindowProperties, AmbientLight, PointLight, Vec4
from panda3d.core import loadPrcFileData

import config
from game.solar_system import SolarSystem
from game.spaceship import Spaceship
from game.camera_controller import CameraController
from game.ui import GameUI


# Configure Panda3D
loadPrcFileData("", f"win-size {config.WINDOW_WIDTH} {config.WINDOW_HEIGHT}")
loadPrcFileData("", "window-title Space Explorer")


class SpaceExplorerApp(ShowBase):
    """Main game application class."""

    def __init__(self):
        super().__init__()

        # Setup window
        self.setup_window()

        # Setup lighting
        self.setup_lighting()

        # Create star background
        self.setup_background()

        # Create solar system
        self.solar_system = SolarSystem(self.render)

        # Create spaceship
        self.spaceship = Spaceship(self.render)

        # Setup camera controller
        self.camera_controller = CameraController(self.camera, self.spaceship)

        # Setup UI
        self.ui = GameUI(self.spaceship, self.solar_system)

        # Setup input handling
        self.setup_input()

        # Start game loop
        self.taskMgr.add(self.update, "update")

    def setup_window(self):
        """Configure window properties."""
        props = WindowProperties()
        props.setTitle(config.WINDOW_TITLE)
        self.win.requestProperties(props)
        self.disableMouse()

    def setup_lighting(self):
        """Setup ambient and sun lighting."""
        # Ambient light
        ambient = AmbientLight("ambient")
        ambient.setColor(Vec4(0.2, 0.2, 0.25, 1))
        ambient_np = self.render.attachNewNode(ambient)
        self.render.setLight(ambient_np)

        # Sun point light
        sun_light = PointLight("sun")
        sun_light.setColor(Vec4(1.5, 1.4, 1.2, 1))
        sun_light.setAttenuation((1, 0, 0.00001))
        self.sun_light_np = self.render.attachNewNode(sun_light)
        self.sun_light_np.setPos(0, 0, 0)
        self.render.setLight(self.sun_light_np)

    def setup_background(self):
        """Create star field background."""
        self.setBackgroundColor(0.02, 0.02, 0.05)

    def setup_input(self):
        """Setup keyboard input handlers."""
        # Movement keys
        self.keys = {
            "forward": False,
            "backward": False,
            "yaw_left": False,
            "yaw_right": False,
            "roll_left": False,
            "roll_right": False,
            "pitch_up": False,
            "pitch_down": False,
            "boost": False,
            "brake": False,
        }

        # Key bindings
        self.accept("w", self.set_key, ["forward", True])
        self.accept("w-up", self.set_key, ["forward", False])
        self.accept("s", self.set_key, ["backward", True])
        self.accept("s-up", self.set_key, ["backward", False])

        self.accept("a", self.set_key, ["yaw_left", True])
        self.accept("a-up", self.set_key, ["yaw_left", False])
        self.accept("d", self.set_key, ["yaw_right", True])
        self.accept("d-up", self.set_key, ["yaw_right", False])

        self.accept("q", self.set_key, ["roll_left", True])
        self.accept("q-up", self.set_key, ["roll_left", False])
        self.accept("e", self.set_key, ["roll_right", True])
        self.accept("e-up", self.set_key, ["roll_right", False])

        self.accept("arrow_up", self.set_key, ["pitch_up", True])
        self.accept("arrow_up-up", self.set_key, ["pitch_up", False])
        self.accept("arrow_down", self.set_key, ["pitch_down", True])
        self.accept("arrow_down-up", self.set_key, ["pitch_down", False])

        self.accept("space", self.set_key, ["boost", True])
        self.accept("space-up", self.set_key, ["boost", False])
        self.accept("lshift", self.set_key, ["brake", True])
        self.accept("lshift-up", self.set_key, ["brake", False])

        # Toggle help
        self.accept("h", self.ui.toggle_help)

        # Escape to quit
        self.accept("escape", self.quit)

    def set_key(self, key, value):
        """Set key state."""
        self.keys[key] = value

    def update(self, task):
        """Main game loop update."""
        dt = globalClock.getDt()

        # Update spaceship
        self.spaceship.update(dt, self.keys)

        # Update camera
        self.camera_controller.update(dt)

        # Update UI
        self.ui.update()

        return task.cont

    def quit(self):
        """Exit the game."""
        self.userExit()

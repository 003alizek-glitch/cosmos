"""Solar system generation with sun and planets."""

import math
from panda3d.core import Vec3, Vec4

import config
from game.geometry import make_sphere


class CelestialBody:
    """Represents a planet or sun."""

    def __init__(self, name, position, radius, color, node):
        self.name = name
        self.position = position
        self.radius = radius
        self.color = color
        self.node = node


class SolarSystem:
    """Manages the solar system - sun and planets."""

    def __init__(self, render):
        self.render = render
        self.bodies = []
        self.planets = []

        self.create_sun()
        self.create_planets()

    def create_sun(self):
        """Create the sun at the center."""
        sun = make_sphere("sun", radius=config.SUN_RADIUS, color=(*config.SUN_COLOR, 1))
        sun.setPos(0, 0, 0)
        sun.reparentTo(self.render)

        # Make sun emissive (unlit)
        sun.setLightOff()

        self.sun = CelestialBody(
            name="Sun",
            position=Vec3(0, 0, 0),
            radius=config.SUN_RADIUS,
            color=config.SUN_COLOR,
            node=sun,
        )
        self.bodies.append(self.sun)

    def create_planets(self):
        """Create all planets in the solar system."""
        for i, planet_data in enumerate(config.PLANETS):
            # Calculate position on orbit (spread planets around)
            angle = (i / len(config.PLANETS)) * 2 * math.pi
            x = planet_data["orbit_radius"] * math.cos(angle)
            y = planet_data["orbit_radius"] * math.sin(angle)
            position = Vec3(x, y, 0)

            # Create planet model
            planet_node = make_sphere(
                planet_data["name"],
                radius=planet_data["radius"],
                color=(*planet_data["color"], 1)
            )
            planet_node.setPos(position)
            planet_node.reparentTo(self.render)

            planet = CelestialBody(
                name=planet_data["name"],
                position=position,
                radius=planet_data["radius"],
                color=planet_data["color"],
                node=planet_node,
            )

            self.bodies.append(planet)
            self.planets.append(planet)

    def get_nearest_planet(self, position):
        """Find the nearest planet to a given position."""
        nearest = None
        min_distance = float("inf")

        for planet in self.planets:
            distance = (planet.position - position).length()
            if distance < min_distance:
                min_distance = distance
                nearest = planet

        return nearest, min_distance

    def get_all_bodies(self):
        """Return all celestial bodies."""
        return self.bodies

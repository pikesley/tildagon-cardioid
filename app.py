from math import radians
from random import randint, random

from events.input import BUTTON_TYPES, Buttons
from system.eventbus import eventbus
from system.patterndisplay.events import PatternDisable
from tildagonos import tildagonos

import app

from .common.background import Background
from .common.gamma import gamma_corrections
from .common.map_value import map_value, scaled_random
from .common.rgb_from_hue import rgb_from_hue
from .common.vector import Vector
from .lib.line import Line


class Cardioid(app.App):
    """Cardioid."""

    def __init__(self):
        """Construct."""
        eventbus.emit(PatternDisable())
        self.button_states = Buttons(self)

        self.radius = 120
        self.reset()

    def reset(self):
        """Start again."""
        self.blanked = False
        self.angle = scaled_random(0, 359)
        self.hue = random()
        self.spots = randint(20, 50)
        self.factor = scaled_random(0.1, 2.0)
        self.factor_step = scaled_random(0.01, 0.04)
        self.angle_step = randint(0, 2)
        self.hue_step = scaled_random(0.01, 0.02)
        self.opacity = scaled_random(0.2, 0.9)

    def update(self, _):
        """Update."""
        self.scan_buttons()

        self.angle = (self.angle + self.angle_step) % 360
        self.hue += self.hue_step
        self.factor += self.factor_step
        if self.factor >= self.spots:
            self.reset()

        self.light_leds()

    def draw(self, ctx):
        """Draw."""
        ctx.rotate(radians(self.angle))
        self.overlays = []

        if not self.blanked:
            self.overlays.append(Background())
            self.blanked = True

        for i in range(self.spots):
            self.overlays.append(
                Line(
                    self.get_vector(i),
                    self.get_vector(i * self.factor),
                    rgb_from_hue(self.hue),
                    opacity=self.opacity,
                )
            )

        self.draw_overlays(ctx)

    def get_vector(self, index):
        """Get a vector."""
        angle = map_value(index % self.spots, 0, self.spots, 0, 360)
        vec = Vector(self.radius, 0)
        vec.rotate(angle)
        return vec

    def scan_buttons(self):
        """Buttons."""
        if self.button_states.get(BUTTON_TYPES["CANCEL"]):
            self.button_states.clear()
            self.minimise()

        if self.button_states.get(BUTTON_TYPES["CONFIRM"]):
            self.button_states.clear()
            self.reset()

    def light_leds(self):
        """Light lights."""
        brightness = 0.5
        colour = [
            gamma_corrections[int(c * brightness * 255)] for c in rgb_from_hue(self.hue)
        ]

        for index in range(12):
            tildagonos.leds[index + 1] = colour

        colour = [
            gamma_corrections[int(c * brightness * 255)]
            for c in rgb_from_hue(self.hue + 0.5)
        ]

        for index in range(6):
            tildagonos.leds[index + 13] = colour

        tildagonos.leds.write()


__app_export__ = Cardioid

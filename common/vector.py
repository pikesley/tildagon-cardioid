# https://www.reddit.com/r/learnpython/comments/l33xe9/comment/gkbbysq/
from math import atan2, cos, degrees, radians, sin, sqrt


# TODO: `rotate`, `get_angle`?
class Vector:
    """A Vector."""

    def __init__(self, x, y, z=0):
        """Construct."""
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, other):
        """Add them."""
        return Vector(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other):
        """Subtract them."""
        return Vector(self.x - other.x, self.y - other.y, self.z - other.z)

    def __mul__(self, other):
        """Multiply."""
        return Vector(other * self.x, other * self.y, other * self.z)

    def dot(self, other):
        """Dot.product."""
        return self.x * other.x + self.y * other.y + self.z * other.z

    def __getitem__(self, key):  # noqa: RET503
        """`v["x"]`."""
        if key == "x":
            return self.x
        if key == "y":
            return self.y

        if key == "z":
            return self.z

    def __setitem__(self, key, value):
        """`v["y"] = 1`."""
        if key == "x":
            self.x = value
        if key == "y":
            self.y = value
        if key == "z":
            self.z = value

    @property
    def magnitude(self):
        """Magnitude."""
        return sqrt(self.x**2 + self.y**2 + self.z**2)

    def set_magnitude(self, new_magnitude):
        """Set the magnitude."""
        current_magnitude = self.magnitude
        self.x = self.x * (new_magnitude / current_magnitude)
        self.y = self.y * (new_magnitude / current_magnitude)
        self.z = self.z * (new_magnitude / current_magnitude)

    @property
    def coords(self):
        """Get x and y."""
        return (self.x, self.y, self.z)

    def copy(self):
        """Copy ourself."""
        return Vector(self.x, self.y, self.z)

    def invert(self, component):
        """Invert a component."""
        self[component] *= -1

    def rotate(self, angle):
        """Rotate by angle, in *degrees*, x-y only."""
        rads = radians(angle)
        x = (cos(rads) * self.x) - (sin(rads) * self.y)
        y = (sin(rads) * self.x) + (cos(rads) * self.y)

        self.x = x
        self.y = y

    @classmethod
    def from_matrix(cls, matrix):
        """Vector from Matrix."""
        x = matrix.values[0][0]
        y = matrix.values[1][0]
        try:
            z = matrix.values[2][0]
        except IndexError:
            z = 0
        return Vector(x, y, z)

    @property
    def heading(self):
        """Which way are we facing (in 2 dimensions)?"""
        return degrees(atan2(self.y, self.x)) % 360

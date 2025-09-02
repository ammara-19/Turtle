from Point import Point
import math

class Pen:
    def __init__(self, canvas):
        self._canvas = canvas     # Assumed to have an add_line(Point, Point) method
        self._cp = Point(0, 0)    # Current position
        self._angle = 0
    def move_to(self, x, y):
        """Moves the pen to a new position without drawing"""
        self._cp = Point(x, y)

    def line_to(self, x, y):
        """Draws a line from the current position to the new point.
        Updates current position afterward."""
        new_point = Point(x, y)
        self._canvas.add_line(self._cp, new_point)
        self._cp = new_point

    def get_position(self):
        """Returns the current position of the pen"""
        return self._cp
    def forward(self, distance=50):
        rad = math.radians(self._angle)
        new_x = self._cp.x + distance * math.cos(rad)
        new_y = self._cp.y - distance * math.sin(rad)
        self.line_to(new_x, new_y)

    def turn_right(self, angle=90):
        self._angle -= angle
    def turn_left(self, angle=90):
        self._angle += angle
    
    def get_position(self):
        return self._cp
        

class Point:
    def __init__(self, x=0, y=0):
        self._x = x
        self._y = y

    @property       #property for x (or more like a getter)
    def x(self):
        return self._x
    @x.setter
    def x(self, x):
        self._x = x

    @property       #property for y (or more like a getter)
    def y(self):
        return self._y
    @y.setter
    def y(self, y):
        self._y = y

    def __str__(self):
        return f"({self._x}, {self._y})"
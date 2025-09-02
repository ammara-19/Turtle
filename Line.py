from Point import Point
class Line:
    def __init__(self, start: Point, end: Point):
        self._start = start
        self._end = end

    @property       #property for start
    def start(self):
        return self._start
    @start.setter
    def start(self, value: Point):
        self._start = value

    @property       #property for end
    def end(self):
        return self._end
    @end.setter
    def end(self, value: Point):
        self._end = value

    @property       #computed property for length
    def length(self):
        dx = self._end.x - self._start.x
        dy = self._end.y - self._start.y
        return (dx ** 2 + dy ** 2) ** 0.5  #distance formula

    def __str__(self):
        return f"Line1 from {self._start} → {self._end}, Length = {self.length:.2f}"
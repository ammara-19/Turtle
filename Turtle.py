from Pen import Pen
class Turtle:
    def __init__(self, canvas):
        self.pen = Pen (canvas)
    
    def run(self, commands):
        for cmd in commands:
            if cmd == "F":
                self.pen.forward(50)
            elif cmd == "+":
                self.pen.turn_right(90)
            elif cmd == "-":
                self.pen.turn_left(90)
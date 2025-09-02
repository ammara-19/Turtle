import tkinter as tk
from Canvas import TKpanel
from Pen import Pen
from Turtle import Turtle

class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Drawing App")

        # Create your custom canvas
        self.canvas = TKpanel(self.root, width=500, height=500)
        self.canvas.pack()

        # Create a Pen object to draw on the canvas
        self.turtle = Turtle(self.canvas)
        self.turtle.pen.move_to(200,200)

        '''for Canvas.py'''
        # Example drawing
    # self.draw_shape()

    # def draw_shape(self):
    #     self.pen.move_to(100, 100)
    #     self.pen.line_to(200, 100)
    #     self.pen.line_to(200, 200)
    #     self.pen.line_to(100, 200)
    #     self.pen.line_to(100, 100)
    
    def run(self):
        commands = input("Enter the command \n")
        self.turtle.run(commands)
        self.root.mainloop()
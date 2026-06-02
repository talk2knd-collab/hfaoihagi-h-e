class Rectarea:
    def __init__(self, length, width):
        self.length=length
        self.width=width

    def area(self):
        return self.length*self.width
    
rect_1=Rectarea(100,80)
print("Area of the rectangle is",rect_1.area())

class Rectangle():
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    @property

    def width(self):
        return self._width

    @width.setter
    def width(self, n):
        if(n <= 0):
            raise ValueError("Width must be greater than 0")
        else:
            self._width = n
        
    @property
    def height(self):
        return self._height

    @height.setter
    def height(self, n):
        if(n <= 0):
            raise ValueError("height must be greater than 0")
        else:
            self._height = n

    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)

    def __eq__(self, rect):
        return(rect.width == self.width and rect.height == self.height)

    def __repr__(self):
        return f"Rectangle({self.width}, {self.height})"

r = Rectangle(3, 4)

r.area()
r.perimeter()
print(r)
r == Rectangle(3, 4)
r == Rectangle(4, 3)

# Rectangle(0, 5)
# Rectangle(2, -1)
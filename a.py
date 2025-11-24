class shap:
    def area(self, *args):
        if len(args) == 1:
            radius = args[0]
            return 3.14 * radius * radius
        elif len(args) == 2:
            length = args[0]
            breadth = args[1]
            if length == breadth:
                return length * breadth  
            else:
                return length * breadth  
        elif len(args) == 3:
            side1 = args[0]
            side2 = args[1]
            side3 = args[2]
            s = (side1 + side2 + side3) / 2
            return (s * (s - side1) * (s - side2) * (s - side3)) ** 0.5  # Area of triangle using Heron's formula
        else:
            raise ValueError("Invalid number of arguments")
aa = shap()
print(aa.area(5))      # Circle with radius 5
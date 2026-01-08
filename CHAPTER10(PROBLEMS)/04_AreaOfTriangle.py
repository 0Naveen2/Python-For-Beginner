def areaOfTriangle(base,height):
    return (base*height)/2

base = int(input("Enter base of the triangle: "))
height = int(input("Enter height of the triangle: "))
print(f"Area of the triangle is: {round((areaOfTriangle(base,height)),2)}")
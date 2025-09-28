
def rectangle_area(length,width):
    return length * width

length = int(input("Please enter length:"))
width = int(input("Please enter width:"))
area = rectangle_area(length,width)   
print("rectangel_area:",area)


def rectangle_perimeter(length,width):
    return 2 * (length + width)

length = int(input("Please enter length:"))
width = int(input("Please enter width:"))
perimeter = rectangle_perimeter(length,width)
print("rectangle_perimeter:",perimeter)
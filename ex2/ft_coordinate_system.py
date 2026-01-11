#!/usr/bin/env python3

def distance_calculator(x1, y1, z1, x2, y2, z2):
	import math
	distance = math.sqrt(((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2))
	return distance


def parse_coordinates(coordinates: str):
    print(f"parsing cooordinates: {coordinates}")
    crd_tab = coordinates.split(",")
    crd_tup = (crd_tab[0], crd_tab[1], crd_tab[2])
    return crd_tup
    

def coordinate_system():
    print("=== Game Coordinate System ===\n")
    point1 = (10, 20, 5)
    O_point = (0, 0, 0)
    print(f"Position created: {point1}")
    print(f"Distance between {O_point} and {point1}: "
			f"{distance_calculator(point1[0], point1[1], point1[2],
				O_point[0], O_point[1], O_point[2]):.2f}\n")
    import sys
    if len(sys.argv) == 1:
        print(f"No coordinates provided. Usage: python3 {sys.argv[0]} <""x1,y1,z1:""> <""x2,y2,z2:""> ...")
        return
    coordinates = []
    for arg in sys.argv[1:]:
        try:
            parse_coordinates(arg)
        except ValueError:
            print(f"  '{arg}' -> Not a valid number ✗")
            return
	






coordinate_system()

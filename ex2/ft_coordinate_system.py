#!/usr/bin/env python3

def distance_calculator(x1, y1, z1, x2, y2, z2):
    import math
    distance = math.sqrt(((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2))
    return distance


def parse_coordinates(coordinates: str):
    try:
        crd_tab = [int(crd) for crd in coordinates.split(",")]
        crd_tup = (crd_tab[0], crd_tab[1], crd_tab[2])
        print(f"parsing cooordinates: {coordinates}")
        return crd_tup
    except ValueError as error:
        print(f"Parsing invalid coordinates: {coordinates}")
        raise error


def coordinate_system():
    print("=== Game Coordinate System ===\n")
    coordinates = (10, 20, 5)
    O_point = (0, 0, 0)
    print(f"Position created: {coordinates}")
    print(f"Distance between {O_point} and {coordinates}: "
          f"{distance_calculator(coordinates[0], coordinates[1],
                                 coordinates[2], O_point[0],
                                 O_point[1], O_point[2]):.2f}\n")
    import sys
    if len(sys.argv) == 1:
        print(f"No coordinates provided. Usage: python3 {sys.argv[0]}"
              "<""x1,y1,z1:""> <""x2,y2,z2:""> ...")
        return
    for arg in sys.argv[1:]:
        try:
            coordinates = parse_coordinates(arg)
            print(f"Parsed position: {coordinates}")
            print(f"Distance between {O_point} and {coordinates}: "
                  f"{distance_calculator(coordinates[0], coordinates[1],
                                         coordinates[2], O_point[0],
                                         O_point[1], O_point[2]):.2f}\n")
        except ValueError as error:
            print(f"Error parsing coordinate: {error}")
            print(f"Error details - Type: {type(error)}, Args: ({error})\n")
    (x, y, z) = coordinates
    print("Unpacking demonstration:")
    print(f"Player at x={x}, y={y}, z={z}")
    print(f"Coordinates: X={x}, Y={y}, Z={z}")


if __name__ == "__main__":
    coordinate_system()

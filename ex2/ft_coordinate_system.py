#!/usr/bin/env python3

import math
import sys


def distance_calculator(x1: int, y1: int, z1: int,
                        x2: int, y2: int, z2: int) -> float:
    """
    Calculates the Euclidean distance between two 3D points.

    Args:
        x1, y1, z1: Coordinates of the first point.
        x2, y2, z2: Coordinates of the second point.

    Returns:
        float: The calculated distance.
    """
    distance = math.sqrt(((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2))
    return distance


def parse_coordinates(coordinates: str) -> tuple[int, int, int]:
    """
    Parses a string of coordinates "x,y,z" into a tuple of integers.

    Args:
        coordinates (str): Input string (e.g., "10,20,5").

    Returns:
        tuple[int, int, int]: The parsed coordinates as (x, y, z).

    Raises:
        ValueError: If parsing fails or input is invalid.
    """
    try:
        crd_tab = [int(crd) for crd in coordinates.split(",")]
        crd_tup = (crd_tab[0], crd_tab[1], crd_tab[2])
        print(f"parsing cooordinates: {coordinates}")
        return crd_tup
    except ValueError as error:
        print(f"Parsing invalid coordinates: {coordinates}")
        raise error


def main() -> None:
    """
    Main function to process coordinates from command line.

    Demonstrates distance calculation, parsing error handling,
    and tuple unpacking.
    """
    print("=== Game Coordinate System ===\n")
    coordinates = (10, 20, 5)
    O_point = (0, 0, 0)
    dist = distance_calculator(coordinates[0], coordinates[1],
                               coordinates[2], O_point[0],
                               O_point[1], O_point[2])
    print(f"Position created: {coordinates}")
    print(f"Distance between {O_point} and {coordinates}: "
          f"{dist:.2f}\n")

    if len(sys.argv) == 1:
        print(f"No coordinates provided. Usage: python3 {sys.argv[0]}"
              "<""x1,y1,z1:""> <""x2,y2,z2:""> ...")
        return
    for arg in sys.argv[1:]:
        try:
            coordinates = parse_coordinates(arg)
            dist = distance_calculator(coordinates[0], coordinates[1],
                                       coordinates[2], O_point[0],
                                       O_point[1], O_point[2])
            print(f"Parsed position: {coordinates}")
            print(f"Distance between {O_point} and {coordinates}: "
                  f"{dist:.2f}\n")
        except ValueError as error:
            print(f"Error parsing coordinate: {error}")
            print(f"Error details - Type: {type(error)}, Args: ({error})\n")
    (x, y, z) = coordinates
    print("Unpacking demonstration:")
    print(f"Player at x={x}, y={y}, z={z}")
    print(f"Coordinates: X={x}, Y={y}, Z={z}")


if __name__ == "__main__":
    main()

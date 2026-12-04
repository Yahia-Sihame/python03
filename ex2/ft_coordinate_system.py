import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        raw = input("Enter new coordinates as floats in format 'x,y,z': ")
        parts = raw.split(",")
        if parts[0] == "" or parts[1] == "" or parts[1] == "":
            print("Invalid syntax")
            continue

        coords: list[float] = []
        valid = True
        for cord in parts:
            cleaned = cord.strip()
            try:
                coords.append(float(cleaned))
            except ValueError as e:
                print(f"Error on parameter '{cleaned}': {e}")
                valid = False
                break

        if valid:
            return (coords[0], coords[1], coords[2])


if __name__ == "__main__":
    print("=== Game Coordinate System ===")
    print()
    print("Get a first set of coordinates")
    cordinate = get_player_pos()
    print(f"Got a first tuple: {cordinate}")
    print(
        f"It includes: X={cordinate[0]}, Y={cordinate[1]}, Z={cordinate[2]}"
    )
    dist_center = round(
        math.sqrt(cordinate[0]**2 + cordinate[1]**2 + cordinate[2]**2),
        4,
    )
    print(f"Distance to center: {dist_center}")
    print()
    print("Get a second set of coordinates")
    cordinate2 = get_player_pos()
    dist_two = round(
        math.sqrt(
            (cordinate2[0] - cordinate[0])**2
            + (cordinate2[1] - cordinate[1])**2
            + (cordinate2[2] - cordinate[2])**2
        ),
        4,
    )
    print(f"Distance between the 2 sets of coordinates: {dist_two}")

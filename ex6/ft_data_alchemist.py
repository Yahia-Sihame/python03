import random


if __name__ == "__main__":
    print("=== Game Data Alchemist ===")
    player_names: list[str] = [
        "Alice",
        "Charlie",
        "Emma",
        "Gregory",
        "Liam",
        "bob",
        "dylan",
        "john",
        "kevin",
    ]
    print(f"Initial list of players: {player_names}")

    all_capitalized: list[str] = [name.capitalize() for name in player_names]
    print(f"New list with all names capitalized: {all_capitalized}")

    capitalized_only: list[str] = [
        name for name in player_names if name == name.capitalize()
    ]
    print(f"New list of capitalized names only: {capitalized_only}")

    score_dict: dict[str, int] = {
        name: random.randint(1, 1000) for name in all_capitalized
    }
    print(f"Score dict: {score_dict}")

    total: int = sum(score_dict.values())
    if len(score_dict) > 0:
        average: float = total / len(score_dict)
    else:
        average = 0.0
    print(f"Score average is {round(average, 2)}")

    high_scores: dict[str, int] = {
        name: score_dict[name]
        for name in score_dict
        if score_dict[name] > average
    }
    print(f"High scores: {high_scores}")

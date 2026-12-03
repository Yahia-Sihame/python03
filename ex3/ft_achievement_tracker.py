import random


achievements: list[str] = [
    "Crafting Genius",
    "Strategist",
    "World Savior",
    "Speed Runner",
    "Survivor",
    "Master Explorer",
    "Treasure Hunter",
    "Hidden Path Finder",
    "First Steps",
    "Collector Supreme",
    "Untouchable",
    "Sharp Mind",
    "Boss Slayer",
]


def gen_player_achievements() -> set[str]:
    count = random.randint(3, 8)
    selected = random.sample(achievements, count)
    return set(selected)


if __name__ == "__main__":
    print("=== Achievement Tracker System ===")
    alice = gen_player_achievements()
    bob = gen_player_achievements()
    charlie = gen_player_achievements()
    dylan = gen_player_achievements()

    all_distinct_achievements = alice.union(bob, charlie, dylan)
    common_achievements = alice.intersection(bob, charlie, dylan)

    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")

    print()

    print(f"All distinct achievements: {all_distinct_achievements}")

    print()

    print(f"Common achievements: {common_achievements}")

    print()

    print(f"Only Alice has: {alice.difference(bob, charlie, dylan)}")
    print(f"Only Bob has: {bob.difference(alice, charlie, dylan)}")
    print(f"Only Charlie has: {charlie.difference(bob, alice, dylan)}")
    print(f"Only Dylan has: {dylan.difference(bob, charlie, alice)}")

    print()

    print(f"Alice is missing: {set(achievements).difference(alice)}")
    print(f"Bob is missing: {set(achievements).difference(bob)}")
    print(f"Charlie is missing: {set(achievements).difference(charlie)}")
    print(f"Dylan is missing: {set(achievements).difference(dylan)}")

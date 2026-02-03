#!/usr/bin/env python3

from typing import Any


def get_game_data() -> list[dict[str, Any]]:
    """
    Returns a sample dataset of player information.

    Returns:
        list[dict]: A list of dictionaries, where each dict represents
        a player.
    """
    return [
        {
            "user": "alice", "score": 2300, "region": "north",
            "achievements": ["first_kill", "level_10", "boss_slayer"]
        },
        {
            "user": "bob", "score": 1800, "region": "east",
            "achievements": ["first_kill", "merchant"]
        },
        {
            "user": "charlie", "score": 2150, "region": "north",
            "achievements": ["first_kill", "level_10", "pvp_king"]
        },
        {
            "user": "diana", "score": 2050, "region": "central",
            "achievements": ["explorer"]
        }
    ]


def demonstrate_list_comprehensions(data: list[dict[str, Any]]) -> None:
    """
    Demonstrates the use of List Comprehensions for filtering and
    transforming data.

    Args:
        data: The player dataset.
    """
    print("=== List Comprehension Examples ===")

    high_scorers = [p["user"] for p in data if p["score"] > 2000]
    print(f"High scorers (>2000): {high_scorers}")

    scores_doubled = [p["score"] * 2 for p in data]
    print(f"Scores doubled: {scores_doubled}")

    active_players = [p["user"] for p in data]
    print(f"Active players: {active_players}")


def demonstrate_dict_comprehensions(data: list[dict[str, Any]]) -> None:
    """
    Demonstrates the use of Dict Comprehensions for creating mappings.

    Args:
        data: The player dataset.
    """
    print("\n=== Dict Comprehension Examples ===")

    player_scores = {p["user"]: p["score"] for p in data}
    print(f"Player scores: {player_scores}")

    categories = ["high", "medium", "low"]
    score_cats = {
        cat: len([
            p for p in data
            if (cat == "high" and p["score"] > 2000)
            or (cat == "medium" and 1000 <= p["score"] <= 2000)
            or (cat == "low" and p["score"] < 1000)
        ])
        for cat in categories
    }
    print(f"Score categories: {score_cats}")

    ach_counts = {p["user"]: len(p["achievements"]) for p in data}
    print(f"Achievement counts: {ach_counts}")


def demonstrate_set_comprehensions(data: list[dict[str, Any]]) -> set[str]:
    """
    Demonstrates the use of Set Comprehensions for extracting unique values.

    Args:
        data: The player dataset.

    Returns:
        set[str]: The set of all unique achievements found.
    """
    print("\n=== Set Comprehension Examples ===")

    unique_players = {p["user"] for p in data}
    print(f"Unique players: {unique_players}")

    unique_achievements = {
        ach
        for p in data
        for ach in p["achievements"]
    }
    print(f"Unique achievements: {unique_achievements}")

    active_regions = {p["region"] for p in data}
    print(f"Active regions: {active_regions}")

    return unique_achievements


def display_combined_analysis(data: list[dict[str, Any]],
                              unique_ach_set: set[str]) -> None:
    """
    Displays a final summary combining metrics from previous steps.

    Args:
        data: The player dataset.
        unique_ach_set: The set of unique achievements.
    """
    print("\n=== Combined Analysis ===")

    total_players = len(data)
    total_unique = len(unique_ach_set)

    avg_score = sum(p["score"] for p in data) / total_players

    top = max(data, key=lambda x: x["score"])

    print(f"Total players: {total_players}")
    print(f"Total unique achievements: {total_unique}")
    print(f"Average score: {avg_score:.1f}")
    print(f"Top performer: {top['user']} "
          f"({top['score']} points, {len(top['achievements'])} achievements)")


def main() -> None:
    print("=== Game Analytics Dashboard ===\n")

    data = get_game_data()

    demonstrate_list_comprehensions(data)
    demonstrate_dict_comprehensions(data)

    unique_ach = demonstrate_set_comprehensions(data)

    display_combined_analysis(data, unique_ach)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3

def get_game_data():
    return [
        {
            "user": "alice", "score": 2300, "region": "north", "active": True,
            "achievements": ["first_kill", "level_10", "boss_slayer",
                             "collector", "speed_run"]
        },
        {
            "user": "bob", "score": 1800, "region": "east", "active": True,
            "achievements": ["first_kill", "level_10", "merchant"]
        },
        {
            "user": "charlie", "score": 2150, "region": "north",
            "active": True,
            "achievements": ["first_kill", "level_10", "pvp_king",
                             "boss_slayer", "veteran", "lucky", "strategist"]
        },
        {
            "user": "diana", "score": 2050, "region": "central",
            "active": False,
            "achievements": ["first_kill", "explorer"]
        },
        {
            "user": "eve", "score": 900, "region": "east", "active": False,
            "achievements": ["newbie"]
        },
        {
            "user": "frank", "score": 1200, "region": "north", "active": False,
            "achievements": []
        }
    ]


def print_list_analytics(data):
    print("=== List Comprehension Examples ===")

    high_scorers = [p["user"] for p in data if p["score"] > 2000]
    print(f"High scorers (>2000): {high_scorers}")

    doubled = [p["score"] * 2 for p in data if p["score"] > 2000]
    print(f"Scores doubled: {doubled}")

    active_players = [p["user"] for p in data if p["active"]]
    print(f"Active players: {active_players}")


def print_dict_analytics(data):
    print("\n=== Dict Comprehension Examples ===")

    top_3 = sorted(data, key=lambda x: x["score"], reverse=True)[:3]
    player_scores = {p["user"]: p["score"] for p in top_3}
    print(f"Player scores: {player_scores}")

    score_cats = {
        "high": len([p for p in data if p["score"] > 2000]),
        "medium": len([p for p in data if 1000 < p["score"] <= 2000]),
        "low": len([p for p in data if p["score"] <= 1000])
    }
    print(f"Score categories: {score_cats}")

    ach_counts = {p["user"]: len(p["achievements"]) for p in top_3}
    print(f"Achievement counts: {ach_counts}")


def print_set_analytics(data):
    print("\n=== Set Comprehension Examples ===")

    unique_players = {p["user"] for p in data if p["score"] > 1500}
    print(f"Unique players: {sorted(list(unique_players))}")

    unique_achievements = {
        ach
        for p in data
        for ach in p["achievements"]
    }
    display_ach = list(unique_achievements)[:3]
    print(f"Unique achievements: {set(display_ach)} (truncated)")

    unique_regions = {p["region"] for p in data}
    print(f"Active regions: {unique_regions}")

    return unique_achievements


def print_summary(data, unique_ach_set):
    print("\n=== Combined Analysis ===")

    total_players = len(data)
    total_unique = len(unique_ach_set)

    total_score = sum(p["score"] for p in data)
    avg_score = total_score / total_players if total_players else 0

    top_performer = max(data, key=lambda x: x["score"])
    top_ach_count = len(top_performer["achievements"])

    print(f"Total players: {total_players}")
    print(f"Total unique achievements: {total_unique}")
    print(f"Average score: {avg_score:.1f}")
    print(f"Top performer: {top_performer['user']} "
          f"({top_performer['score']} points, {top_ach_count} achievements)")


def main():
    print("=== Game Analytics Dashboard ===\n")
    dataset = get_game_data()

    print_list_analytics(dataset)
    print_dict_analytics(dataset)
    unique_ach_set = print_set_analytics(dataset)
    print_summary(dataset, unique_ach_set)


if __name__ == "__main__":
    main()

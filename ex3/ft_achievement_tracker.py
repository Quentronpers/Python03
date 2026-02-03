#!/usr/bin/env python3

def main() -> None:
    """
    Demonstrates the use of Sets for tracking player achievements.

    Performs set operations like union, intersection, and difference
    to analyze common, unique, and rare achievements among players.
    """
    alice_set = {'first_kill', 'level_10', 'treasure_hunter', 'speed_demon'}
    bob_set = {'first_kill', 'level_10', 'boss_slayer', 'collector'}
    charlie_set = {'level_10', 'treasure_hunter', 'boss_slayer',
                   'speed_demon', 'perfectionist'}
    print("=== Achievement Tracker System ===\n")
    print(f"Player alice achievements: {alice_set}")
    print(f"Player bob achievements: {bob_set}")
    print(f"Player charlie achievements: {charlie_set}")
    print("\n=== Achievement Analytics ===\n")
    u_achivement = alice_set.union(bob_set, charlie_set)
    print(f"All unique achievements: {u_achivement}")
    print(f"Total unique achievements: {len(u_achivement)}\n")
    c_achivement = u_achivement.intersection(alice_set, bob_set, charlie_set)
    print(f"Common to all players: {c_achivement}")
    u_alice = alice_set.difference(bob_set, charlie_set)
    u_bob = bob_set.difference(alice_set, charlie_set)
    u_charlie = charlie_set.difference(alice_set, bob_set)
    r_achivement = u_alice.union(u_bob, u_charlie)
    print(f"Rare achievements (1 player): {r_achivement}\n")
    AvB_c = alice_set.intersection(bob_set)
    print("=== Alice vs Bob ===\n")
    print(f"Alice vs Bob common: {AvB_c}")
    print(f"Alice unique: {alice_set.difference(bob_set)}")
    print(f"Bob unique: {bob_set.difference(alice_set)}")


if __name__ == "__main__":
    main()

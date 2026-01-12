#!/usr/bin/env python3

import time
import random


def stream_game_events(count):
    names = ["Alice", "Bob", "Charlie", "Dave", "Eve", "Frank"]
    actions = ["killed monster", "found treasure", "leveled up",
               "joined guild", "crafted item"]

    for i in range(1, count + 1):
        event = {
            "id": i,
            "player": random.choice(names),
            "level": random.randint(1, 20),
            "action": random.choice(actions)
        }
        yield event


def stream_fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


def stream_primes(n):
    count = 0
    num = 2
    while count < n:
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            yield num
            count += 1
        num += 1


def process_analytics(count):
    print("=== Game Data Stream Processor ===\n")
    print(f"Processing {count} game events...\n")

    stats = {
        "high_level": 0,
        "treasure": 0,
        "level_up": 0,
        "processed": 0
    }

    start_time = time.time()

    for event in stream_game_events(count):
        stats["processed"] += 1

        if event["level"] > 10:
            stats["high_level"] += 1

        if event["action"] == "found treasure":
            stats["treasure"] += 1
        elif event["action"] == "leveled up":
            stats["level_up"] += 1

        if stats["processed"] <= 3:
            print(f"Event {event['id']}: Player {event['player']} "
                  f"(level {event['level']}) {event['action']}")
        elif stats["processed"] == 4:
            print("...")

    duration = time.time() - start_time

    print("\n=== Stream Analytics ===")
    print(f"Total events processed: {stats['processed']}")
    print(f"High-level players (10+): {stats['high_level']}")
    print(f"Treasure events: {stats['treasure']}")
    print(f"Level-up events: {stats['level_up']}")
    print("\nMemory usage: Constant (streaming)")
    print(f"Processing time: {duration:.3f} seconds")


def demonstrate_others():
    print("\n=== Generator Demonstration ===")

    fibo = list(stream_fibonacci(10))
    print(f"Fibonacci sequence (first 10): {', '.join(map(str, fibo))}")

    primes = list(stream_primes(5))
    print(f"Prime numbers (first 5): {', '.join(map(str, primes))}")


def main():
    process_analytics(1000)

    demonstrate_others()


if __name__ == "__main__":
    main()

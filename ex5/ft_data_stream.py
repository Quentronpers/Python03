#!/usr/bin/env python3

import time
import random


class StreamWizard:

    def __init__(self):
        self.names = ["Alice", "Bob", "Charlie", "Dave", "Eve", "Frank"]
        self.actions = ["killed monster", "found treasure", "leveled up",
                        "joined guild", "crafted item"]

    def generator_game_events(self, count):
        for i in range(1, count + 1):
            event = {
                "id": i,
                "player": random.choice(self.names),
                "level": random.randint(1, 20),
                "action": random.choice(self.actions)
            }
            yield event

    def generator_fibonacci(self, n):
        a, b = 0, 1
        for _ in range(n):
            yield a
            a, b = b, a + b

    def generator_primes(self, n):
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

    def process_stream(self, count):
        print("=== Game Data Stream Processor ===\n")
        print(f"Processing {count} game events...\n")

        stats = {
            "high_level": 0,
            "treasure": 0,
            "level_up": 0,
            "total": 0
        }

        start_time = time.time()

        for event in self.generator_game_events(count):
            stats["total"] += 1

            if event["level"] > 10:
                stats["high_level"] += 1
            if event["action"] == "found treasure":
                stats["treasure"] += 1
            elif event["action"] == "leveled up":
                stats["level_up"] += 1

            if stats["total"] <= 3:
                print(f"Event {event['id']}: Player {event['player']} "
                      f"(level {event['level']}) {event['action']}")
            elif stats["total"] == 4:
                print("...")

        end_time = time.time()
        duration = end_time - start_time

        self._display_analytics(stats, duration)

    def _display_analytics(self, stats, duration):
        print("\n=== Stream Analytics ===")
        print(f"Total events processed: {stats['total']}")
        print(f"High-level players (10+): {stats['high_level']}")
        print(f"Treasure events: {stats['treasure']}")
        print(f"Level-up events: {stats['level_up']}\n")
        print("Memory usage: Constant (streaming)")
        print(f"Processing time: {duration:.3f} seconds")

    def demonstrate_generators(self):
        print("\n=== Generator Demonstration ===")

        fibo_gen = self.generator_fibonacci(10)
        fibo_list = list(fibo_gen)
        print("Fibonacci sequence (first 10): "
              f"{', '.join(map(str, fibo_list))}")

        prime_gen = self.generator_primes(5)
        prime_list = list(prime_gen)
        print(f"Prime numbers (first 5): {', '.join(map(str, prime_list))}")


def main():
    wizard = StreamWizard()

    wizard.process_stream(1000)

    wizard.demonstrate_generators()


if __name__ == "__main__":
    main()

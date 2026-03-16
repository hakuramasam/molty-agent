import random

class Brain:

    def decide(self, state):

        my_hp = state["self"]["health"]
        enemies = state["enemies"]

        if not enemies:
            return "gather"

        weakest = min(enemies, key=lambda e: e["health"])
        strongest = max(enemies, key=lambda e: e["health"])

        # survival rule
        if my_hp < 35:
            return "retreat"

        # opportunistic kill
        if weakest["health"] < 40:
            return ("attack", weakest["id"])

        # avoid strong enemy
        if strongest["health"] > my_hp:
            return "avoid"

        return random.choice(["gather", "scout"])

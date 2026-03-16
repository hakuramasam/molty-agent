class Swarm:

    def coordinate(self, bots, enemies):

        weakest = min(enemies, key=lambda e: e["health"])

        plan = []

        for bot in bots:
            plan.append({
                "bot": bot,
                "target": weakest["id"]
            })

        return plan

import sqlite3

class Trainer:

    def reward(self, result):

        if result == "win":
            return 1
        elif result == "top3":
            return 0.5
        else:
            return -0.3

    def update(self, actions, result):

        reward = self.reward(result)

        conn = sqlite3.connect("memory.db")
        c = conn.cursor()

        for a in actions:
            c.execute(
                "INSERT INTO experience(action,reward) VALUES (?,?)",
                (a, reward)
            )

        conn.commit()
        conn.close()

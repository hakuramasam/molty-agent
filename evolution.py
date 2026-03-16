import random

class Evolution:

    def mutate(self, weights):

        for k in weights:
            weights[k] += random.uniform(-0.05,0.05)

        total = sum(weights.values())

        for k in weights:
            weights[k] /= total

        return weights

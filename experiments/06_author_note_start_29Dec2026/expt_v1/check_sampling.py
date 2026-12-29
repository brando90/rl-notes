"""Check Exercise 7.1 by enumeration with exact probabilities. Run with Python 3."""
from fractions import Fraction as F
from itertools import product


def check(theta: F, gamma: F) -> None:
    # 0 stops, 1 advances. Only (1, 1) earns a reward, after decision two.
    paths = ((0,), (1, 0), (1, 1))
    policy = (1 - theta, theta)
    score = (-1 / policy[0], 1 / policy[1])
    total = objective = reinforce = F(0)
    visits = [F(0), F(0)]
    for path in paths:
        mass = F(1)
        for action in path:
            mass *= policy[action]
        total += mass
        reward = int(path == (1, 1))
        objective += mass * gamma * reward
        for t, action in enumerate(path):
            visits[t] += mass * gamma**t
            return_to_go = gamma**(len(path) - 1 - t) * reward
            reinforce += mass * gamma**t * score[action] * return_to_go

    # At the start, advancing leaves one discounted Bernoulli trial.
    # At the solver, advancing wins immediately.
    q = ((0, gamma * theta), (0, 1))
    local = [sum(policy[a] * score[a] * row[a] for a in (0, 1)) for row in q]
    z = sum(visits)
    mu = [v / z for v in visits]
    average = sum(m * g for m, g in zip(mu, local))
    derivative = 2 * gamma * theta
    if not (total == 1 and objective == gamma * theta**2
            and visits == [1, gamma * theta] and sum(mu) == 1
            and local[0] == gamma * theta and local[0] != derivative
            and reinforce == z * average == derivative):
        raise AssertionError((theta, gamma, visits, local, reinforce, average))
    print(theta, gamma, local[0], average, z, derivative)


if __name__ == "__main__":
    print("theta gamma start_only visit_average Z gradient")
    for parameters in product((F(1, 4), F(1, 2), F(3, 4)), (F(1, 2), F(1))):
        check(*parameters)

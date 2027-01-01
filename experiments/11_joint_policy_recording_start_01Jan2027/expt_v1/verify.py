"""Check policy comparisons against independent exact terminal-path sums."""

from fractions import Fraction as F
from itertools import product
from typing import NamedTuple


class Rates(NamedTuple):
    passes: F
    records: F
    per_record: F | None


def bernoulli(probability):
    return ((False, 1 - probability), (True, probability))


def terminal_paths(p, u, q):
    for selected, selection_mass in bernoulli(p):
        applications = bernoulli(u) if selected else ((False, F(1)),)
        for passed, application_mass in applications:
            record_probability = q if selected and not passed else F(1)
            for recorded, recording_mass in bernoulli(record_probability):
                yield selected, passed, recorded, selection_mass * application_mass * recording_mass


def sum_paths(paths):
    passes = sum((mass for _, passed, _, mass in paths if passed), F(0))
    records = sum((mass for _, _, recorded, mass in paths if recorded), F(0))
    joint = sum((mass for _, passed, recorded, mass in paths if passed and recorded), F(0))
    assert joint == passes
    return Rates(passes, records, joint / records if records else None)


def enumerate_rates(p, u, q):
    return sum_paths(tuple(terminal_paths(p, u, q)))


def closed_rates(p, u, q):
    passes = p * u
    records = 1 - (1 - q) * p * (1 - u)
    return Rates(passes, records, passes / records if records else None)


def sign(value):
    return (value > 0) - (value < 0)


def check_finite(p0, p1, u1, q, start, end):
    delta_pass = end.passes - start.passes
    if start.per_record is None or end.per_record is None:
        assert start.records * end.records == 0
        return None
    delta_recorded = end.per_record - start.per_record
    omitted = 1 - q
    scale = 1 - omitted * p0
    numerator = scale * delta_pass + omitted * start.passes * (p1 - p0)
    assert delta_recorded == numerator / (start.records * end.records)
    if p1 > p0:
        per_start_threshold = start.passes / p1
        recorded_threshold = per_start_threshold * (1 - omitted * p1) / scale
        assert sign(delta_pass) == sign(u1 - per_start_threshold)
        assert sign(delta_recorded) == sign(u1 - recorded_threshold)
        assert (delta_pass * delta_recorded < 0) == (
            recorded_threshold < u1 < per_start_threshold
        )
    return sign(delta_pass), sign(delta_recorded)


def quadratic_slope(first, middle, last):
    # Exact derivative at zero for masses evaluated at times 0, 1/2 and 1.
    return 4 * middle - 3 * first - last


def check_tangent(p0, u0, p1, u1, q, start, end):
    middle = enumerate_rates((p0 + p1) / 2, (u0 + u1) / 2, q)
    pass_slope = quadratic_slope(start.passes, middle.passes, end.passes)
    dp, du = p1 - p0, u1 - u0
    expected_pass_slope = u0 * dp + p0 * du
    assert pass_slope == expected_pass_slope
    if start.per_record is None:
        assert start.records == 0
        return False
    record_mass_slope = quadratic_slope(start.records, middle.records, end.records)
    recorded_slope = (pass_slope - start.per_record * record_mass_slope) / start.records
    omitted = 1 - q
    scale = 1 - omitted * p0
    expected_recorded_slope = (
        scale * expected_pass_slope + omitted * start.passes * dp
    ) / start.records**2
    assert recorded_slope == expected_recorded_slope
    if dp > 0 and p0 > 0:
        per_start_threshold = -u0 * dp / p0
        recorded_threshold = per_start_threshold / scale
        assert sign(pass_slope) == sign(du - per_start_threshold)
        assert sign(recorded_slope) == sign(du - recorded_threshold)
        assert (pass_slope * recorded_slope < 0) == (
            recorded_threshold < du < per_start_threshold
        )
    return True


def check_fixed_application(p0, p1, u, q, start, end):
    assert end.passes - start.passes == u * (p1 - p0)
    if start.per_record is None or end.per_record is None:
        assert q == u == 0 and max(p0, p1) == 1
    else:
        assert end.per_record - start.per_record == (
            u * (p1 - p0) / (start.records * end.records)
        )


def check_grid():
    grid = tuple(F(i, 4) for i in range(5))
    policies = tuple(product(grid, repeat=2))
    rates = {}
    path_count = 0
    for p, u, q in product(grid, repeat=3):
        paths = tuple(terminal_paths(p, u, q))
        assert len(paths) == len(set(row[:3] for row in paths)) == 6
        assert all(row[3] >= 0 for row in paths)
        assert sum(row[3] for row in paths) == 1
        path_count += len(paths)
        outcome = sum_paths(paths)
        assert outcome == closed_rates(p, u, q)
        assert (outcome.per_record is None) == (p == 1 and u == q == 0)
        if q == 1:
            assert outcome.per_record == outcome.passes
        rates[p, u, q] = outcome

    comparisons = undefined_finite = undefined_tangents = fixed = 0
    rising_selection = falling_selection = 0
    for q, (p0, u0), (p1, u1) in product(grid, policies, policies):
        start, end = rates[p0, u0, q], rates[p1, u1, q]
        comparisons += 1
        signs = check_finite(p0, p1, u1, q, start, end)
        if signs is None:
            undefined_finite += 1
        elif signs[0] * signs[1] < 0:
            assert p1 != p0
            assert signs == ((-1, 1) if p1 > p0 else (1, -1))
            rising_selection += p1 > p0
            falling_selection += p1 < p0
        undefined_tangents += not check_tangent(p0, u0, p1, u1, q, start, end)
        if u0 == u1:
            check_fixed_application(p0, p1, u0, q, start, end)
            fixed += 1

    assert (len(rates), path_count, comparisons, fixed) == (125, 750, 3125, 625)
    assert (undefined_finite, undefined_tangents) == (49, 25)
    assert rising_selection == falling_selection > 0
    print(f"Endpoint laws: {len(rates)}/{len(rates)}; {path_count} terminal rows")
    print(f"Finite comparisons: {comparisons}/{comparisons}; {undefined_finite} undefined")
    print(f"Affine tangents: {comparisons}/{comparisons}; {undefined_tangents} undefined")
    print(f"Fixed-application comparisons: {fixed}/{fixed} (subset of finite comparisons)")
    print(f"Strict finite reversals: {rising_selection} rising, {falling_selection} falling selection")


def check_examples():
    q = F(1, 2)
    start = enumerate_rates(F(1, 2), F(1, 2), q)
    assert start == Rates(F(1, 4), F(7, 8), F(2, 7))
    # For J(p) = intercept + slope*p, C'(p) has constant numerator.
    witnesses = (
        (F(3, 10), F(-1, 10), F(3, 10), Rates(F(9, 40), F(59, 80), F(18, 59)), F(1, 20)),
        (F(3, 8), F(-1, 4), F(1, 4), Rates(F(3, 16), F(23, 32), F(6, 23)), F(-1, 16)),
    )
    for intercept, slope, u, expected, derivative_numerator in witnesses:
        assert intercept / F(1, 2) + slope == F(1, 2)
        assert intercept / F(3, 4) + slope == u
        end = enumerate_rates(F(3, 4), u, q)
        assert end == expected
        assert end.passes < start.passes
        assert slope + (1 - q) * intercept == derivative_numerator
        assert sign(end.per_record - start.per_record) == sign(derivative_numerator)
        print(f"Witness (p, u) = (3/4, {u}): J={end.passes}, D={end.records}, C={end.per_record}")

    offsets = (F(1, 8), F(1, 16), F(1, 32))
    for h in offsets:
        for k in (0, 1, 2):
            p = 1 - h
            outcome = enumerate_rates(p, k * h / p, F(0))
            assert outcome.records == (1 + k) * h
            assert outcome.per_record == F(k, 1 + k)
        assert enumerate_rates(F(1), h, F(0)).per_record == 1
    print(f"Finite paths: {len(witnesses)}/{len(witnesses)}; singular approaches: "
          f"{4 * len(offsets)}/{4 * len(offsets)}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without Python's -O flag to enable verification.")
    check_grid()
    check_examples()

from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, lcm, perm
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


A = Fraction(1, 4)
B = Fraction(1, 5)


def sign(indices):
    inversions = sum(x > y for i, x in enumerate(indices) for y in indices[i + 1:])
    return (-1) ** inversions


def signed_permutation_difference(n, copies):
    support = ((), (0, 1), (2, 3), (0, 1, 2, 3))
    weights = (Fraction(1), A, B, A * B)
    denominator = lcm(*(weight.denominator for weight in weights))
    counts = tuple((denominator * weight).numerator for weight in weights)
    patterns = []
    for terms in product(range(4), repeat=copies):
        if terms.count(3) % 2 == 0:
            continue
        use = [sum(j in support[t] for t in terms) for j in range(4)]
        if any(count % 2 for count in use):
            continue
        coef = 2
        for t in terms:
            coef *= counts[t]
        patterns.append((terms, coef))

    observed = defaultdict(int)
    for image in permutations(range(n), 4):
        ordered = [tuple(image[j] for j in indices) for indices in support]
        monomials = [tuple(sorted(indices)) for indices in ordered]
        signs = [sign(indices) for indices in ordered]
        for terms, coef in patterns:
            key = tuple(monomials[t] for t in terms)
            term = coef
            for t in terms:
                term *= signs[t]
            observed[key] += term

    divisor = perm(n, 4) * denominator ** copies
    return {key: Fraction(value, divisor) for key, value in observed.items() if value}


def wedge_prediction(n):
    result = {}
    coefficient = 2 * (A * B) ** 2 / (3 * comb(n, 4))
    for support in combinations(range(n), 4):
        for left in combinations(support, 2):
            right = tuple(j for j in support if j not in left)
            for quartic in range(3):
                key = [left, right]
                key.insert(quartic, support)
                result[tuple(key)] = coefficient * sign(left + right)
    return result


def multiply(first, second):
    coefficient, indices = first
    new_coefficient, new_indices = second
    phase = sign(indices + new_indices)
    return coefficient * new_coefficient * phase, tuple(sorted(set(indices) ^ set(new_indices)))


def bridge(n, i, j, k, l):
    value = (1, ())
    for copy, index in [(0, i), (0, j), (1, k), (1, l)]:
        value = multiply(value, (1j, (copy * n + index, 2 * n + index)))
    return value


def check_thermal_weights():
    signs = tuple(product((-1, 1), repeat=2))
    for hypothesis in (1, -1):
        probabilities = {
            (x, y): (1 + A * x + B * y + hypothesis * A * B * x * y) / 4
            for x, y in signs
        }
        assert sum(probabilities.values()) == 1
        assert min(probabilities.values()) > 0
        first_mean = sum(x * probabilities[x, y] for x, y in signs)
        second_mean = sum(y * probabilities[x, y] for x, y in signs)
        cross_mean = sum(x * y * probabilities[x, y] for x, y in signs)
        assert (first_mean, second_mean) == (A, B)
        assert cross_mean - first_mean * second_mean == (hypothesis - 1) * A * B
        odds_ratio = (
            probabilities[1, 1] * probabilities[-1, -1]
            / (probabilities[1, -1] * probabilities[-1, 1])
        )
        if hypothesis == 1:
            assert odds_ratio == 1
        else:
            assert odds_ratio != 1
    print("Thermal weights: full rank, equal quadratic means, Wick and Gibbs checks passed")


def check_twirl(n):
    assert not signed_permutation_difference(n, 1)
    assert not signed_permutation_difference(n, 2)
    difference = signed_permutation_difference(n, 3)
    quadruples = comb(n, 4)
    assert difference == wedge_prediction(n)
    assert len(difference) == 18 * quadruples
    squared_gap = sum(value ** 2 for value in difference.values())
    assert squared_gap == 8 * (A * B) ** 4 / quadruples
    return difference, squared_gap


def check_bridge(n, difference):
    cut = 2 * ((n // 2) // 2)
    terms = 0
    score_gap = 0
    for i, j in combinations(range(cut), 2):
        for k, l in combinations(range(cut, n), 2):
            phase, observed = bridge(n, i, j, k, l)
            expected = (i, j, n + k, n + l, 2 * n + i, 2 * n + j, 2 * n + k, 2 * n + l)
            assert phase == 1 and observed == expected
            score_gap += difference[(i, j), (k, l), (i, j, k, l)]
            terms += 1
    assert terms == comb(cut, 2) * comb(n - cut, 2)
    assert score_gap == 2 * (A * B) ** 2 * terms / (3 * comb(n, 4))
    return terms, score_gap


def occupation_differences(n, difference):
    """Expand the diagonal likelihood difference in the occupation basis."""
    modes = n // 2
    denominator = (2 * (A * B) ** 2 / (3 * comb(n, 4))).denominator
    values = [0] * (1 << (3 * modes))
    for supports, coefficient in difference.items():
        if any((index ^ 1) not in support for support in supports for index in support):
            continue
        mask = sum(
            1 << (copy * modes + index // 2)
            for copy, support in enumerate(supports)
            for index in support
            if index % 2 == 0
        )
        scaled = denominator * coefficient
        assert scaled.denominator == 1
        values[mask] += scaled.numerator

    # The unnormalized Walsh transform evaluates the monomial expansion at
    # every occupation outcome. A set bit represents occupation parity -1.
    stride = 1
    while stride < len(values):
        for base in range(0, len(values), 2 * stride):
            for left in range(base, base + stride):
                right = left + stride
                first, second = values[left], values[right]
                values[left], values[right] = first + second, first - second
        stride *= 2
    return denominator, values


def check_sequential_score(n, difference):
    modes = n // 2
    denominator, likelihoods = occupation_differences(n, difference)
    mask = (1 << modes) - 1
    score_sum = squared_score_sum = weighted_score_sum = 0
    for record, likelihood in enumerate(likelihoods):
        first = record & mask
        second = (record >> modes) & mask
        third = record >> (2 * modes)
        first_sum = modes - 2 * (first ^ third).bit_count()
        second_sum = modes - 2 * (second ^ third).bit_count()
        coincident_sum = modes - 2 * (first ^ second).bit_count()
        score = first_sum * second_sum - coincident_sum
        score_sum += score
        squared_score_sum += score * score
        weighted_score_sum += score * likelihood

    terms = modes * (modes - 1)
    score_gap = Fraction(weighted_score_sum, len(likelihoods) * denominator)
    assert not sum(likelihoods)
    assert not score_sum
    assert squared_score_sum == len(likelihoods) * terms
    assert score_gap == 2 * (A * B) ** 2 * terms / (3 * comb(n, 4))
    return terms, score_gap


def check_relative_links():
    root = Path(__file__).resolve().parents[1]
    inline_link = re.compile(r'\]\(\s*(?:<([^>\n]+)>|([^\s)]+))(?:\s+"[^"]*")?\s*\)')
    missing = []
    for source in sorted(root.rglob("*.md")):
        relative_source = source.relative_to(root)
        if any(part.startswith(".") for part in relative_source.parts):
            continue
        fence = None
        for line_no, line in enumerate(source.read_text(encoding="utf-8").splitlines(), 1):
            stripped = line.lstrip()
            fence_start = stripped[:3]
            if fence:
                if fence_start == fence:
                    fence = None
                continue
            if fence_start in {"```", "~~~"}:
                fence = fence_start
                continue
            for angled, plain in inline_link.findall(line):
                target = urlsplit(angled or plain)
                if target.scheme or target.netloc or not target.path or target.path.startswith("/"):
                    continue
                resolved = (source.parent / unquote(target.path)).resolve()
                if not resolved.is_relative_to(root) or not resolved.exists():
                    missing.append(f"{relative_source}:{line_no} → {target.path}")
    if missing:
        raise SystemExit("Missing relative Markdown destinations:\n" + "\n".join(missing))
    print("Relative Markdown file destinations passed")


def main():
    parser = ArgumentParser(description="Verify the finite fermionic readout identities")
    parser.add_argument("--check-links", action="store_true", help="also check relative Markdown files")
    args = parser.parse_args()
    if not __debug__:
        parser.error("run Python without optimization so assertions are enabled")
    check_thermal_weights()
    for n in (6, 8, 12):
        difference, squared_gap = check_twirl(n)
        bridges, bridge_gap = check_bridge(n, difference)
        occupations, occupation_gap = check_sequential_score(n, difference)
        print(
            f"{n // 2} modes: one/two-copy equality, three-copy terms={len(difference)}, "
            f"normalized squared gap={squared_gap}, bridge terms={bridges}, bridge gap={bridge_gap}, "
            f"sequential terms={occupations}, sequential gap={occupation_gap}"
        )
    if args.check_links:
        check_relative_links()


if __name__ == "__main__":
    main()

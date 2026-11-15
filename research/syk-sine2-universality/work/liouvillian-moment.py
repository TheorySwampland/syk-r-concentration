"""Count the leading fixed-grade Liouvillian moments exactly.

Run with uv run python research/syk-sine2-universality/work/liouvillian-moment.py.
The script enumerates finite Wick recipes, without constructing SYK matrices.
"""

from math import factorial


def pairing_word(pair_count):
    """Canonical labels for every perfect matching of 2 * pair_count positions."""
    def extend(word, opened, used):
        if len(word) == 2 * pair_count:
            yield tuple(word)
            return
        if used < pair_count:
            yield from extend(word + [used], opened + (used,), used + 1)
        for label in opened:
            yield from extend(
                word + [label],
                tuple(other for other in opened if other != label),
                used,
            )

    yield from extend([], (), 0)


def signed_recipe_count(word, grade):
    """Attach each fresh quartic to one current index; pair its second use."""
    def extend(position, support, edge, opened, sign):
        if position == len(word):
            assert support == frozenset(range(grade))
            assert not opened
            return sign

        label = word[position]
        if label == len(edge):
            fresh = frozenset(range(grade + 3 * label, grade + 3 * label + 3))
            answer = 0
            for vertex in support:
                current = fresh | {vertex}
                answer += extend(
                    position + 1,
                    support ^ current,
                    edge + (current,),
                    opened + (label,),
                    sign,
                )
            return answer

        current = edge[label]
        if len(current & support) % 2 == 0:
            return 0
        location = opened.index(label)
        crossing_parity = sum(
            len(current & edge[other]) % 2 for other in opened[location + 1:]
        )
        return extend(
            position + 1,
            support ^ current,
            edge,
            opened[:location] + opened[location + 1:],
            sign * (-1) ** crossing_parity,
        )

    return extend(0, frozenset(range(grade)), (), (), 1)


def normalized_moment(grade, pair_count):
    if pair_count == 0:
        return 1
    return sum(
        signed_recipe_count(word, grade)
        for word in pairing_word(pair_count)
    )


def convolution_moment(single, grade, pair_count):
    """Independent prediction from the forest convolution theorem."""
    coefficient = [1] + [0] * pair_count
    for _ in range(grade):
        updated = [0] * (pair_count + 1)
        for total in range(pair_count + 1):
            for left in range(total + 1):
                updated[total] += (
                    factorial(2 * total)
                    // (factorial(2 * left) * factorial(2 * (total - left)))
                    * coefficient[left]
                    * single[total - left]
                )
        coefficient = updated
    return coefficient[pair_count]


def first_return_moment(pair_count):
    """Compute one-root and three-root moments from the separator recursion."""
    single = [1]
    triple = [1]
    for total in range(1, pair_count + 1):
        single.append(sum(
            single[left] * triple[total - 1 - left]
            for left in range(total)
        ))
        triple.append(sum(
            factorial(2 * total)
            // (factorial(2 * first) * factorial(2 * second)
                * factorial(2 * (total - first - second)))
            * single[first] * single[second] * single[total - first - second]
            for first in range(total + 1)
            for second in range(total - first + 1)
        ))
    return single, triple


if __name__ == "__main__":
    order = 4
    single = [normalized_moment(1, n) for n in range(order + 1)]
    for grade in (1, 2, 4):
        result = [normalized_moment(grade, n) for n in range(order + 1)]
        assert result == [
            convolution_moment(single, grade, n) for n in range(order + 1)
        ]
        print(f"grade {grade}: normalized even moments {result}")
        print(f"grade {grade}: transfer even moments "
              f"{[16**n * result[n] for n in range(order + 1)]}")
    assert single == [1, 1, 4, 37, 640]
    print("Exact enumeration and independent-component convolution agree.")
    recursive_single, recursive_triple = first_return_moment(8)
    assert recursive_single[:order + 1] == single
    assert recursive_triple[:order + 1] == [
        convolution_moment(single, 3, n) for n in range(order + 1)
    ]
    print(f"First-return one-root counts: {recursive_single}")
    print(f"First-return three-root counts: {recursive_triple}")
    print("First-return recursion agrees with the direct finite enumeration.")

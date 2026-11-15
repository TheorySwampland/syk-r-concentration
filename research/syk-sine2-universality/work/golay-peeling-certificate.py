"""Verify the exact Golay octad-peeling and real-triangle certificate.

Run with:
    uv run research/syk-sine2-universality/work/golay-peeling-certificate.py
"""

INITIAL = 0x1F25
PEEL = [
    (0x19205A, 0x204A),
    (0xE6C080, 0xA40080),
    (0x438883, 0x400881),
    (0x9821C1, 0x800181),
    (0x183407, 0x100403),
    (0xA401A5, 0x200085),
    (0xC00571, 0xC00401),
    (0xE80483, 0xC00401),
    (0x921065, 0x821001),
]
TRIANGLE = [
    (0xC45405, 0xC00401),
    (0x821C13, 0x821001),
    (0xD20A3, 0x90021),
]


def main() -> None:
    polynomial = sum(1 << exponent for exponent in (11, 9, 7, 6, 5, 1, 0))
    generators = []
    for shift in range(12):
        word = polynomial << shift
        generators.append(word | ((word.bit_count() & 1) << 23))
    code = {0}
    for generator in generators:
        code |= {word ^ generator for word in code}
    assert len(code) == 4096
    assert all(word.bit_count() % 4 == 0 for word in code)
    assert not any(word.bit_count() == 4 for word in code)
    assert INITIAL in code and INITIAL.bit_count() == 8

    processed = {0, INITIAL}
    for step, (octad, tetrad) in enumerate(PEEL, 1):
        assert octad in code and octad.bit_count() == 8
        assert octad not in processed
        assert tetrad.bit_count() == 4 and tetrad & octad == tetrad
        assert all((tetrad & word).bit_count() % 2 == 0 for word in processed)
        processed |= {word ^ octad for word in processed}
        assert len(processed) == 1 << (step + 1)
    assert len(processed) == 1024
    assert (1 << 24) - 1 in processed

    quotient_representatives = []
    cycle_word = 0
    for octad, tetrad in TRIANGLE:
        assert octad in code and octad.bit_count() == 8
        assert octad not in processed
        assert all(octad ^ previous not in processed for previous in quotient_representatives)
        quotient_representatives.append(octad)
        assert tetrad.bit_count() == 4 and tetrad & octad == tetrad
        assert all((tetrad & word).bit_count() % 2 == 0 for word in processed)
        cycle_word ^= tetrad
    assert cycle_word == 0x4B1421
    assert cycle_word in code and cycle_word.bit_count() % 4 == 0

    print("Verified nine octad peels, final code-span dimension 10.")
    print("Verified three distinct nonzero quotient classes and real triangle flux.")
    print("Cycle word:", hex(cycle_word))
    print("Certified generic compressed corank: 1.")


if __name__ == "__main__":
    main()

"""Exact overlap and squared-error checks in cyclic dimension three."""

from itertools import product


def overlap(coordinates, shift, clock):
    coefficients = [0, 0, 0]
    for index in range(3):
        coefficients[(clock * index) % 3] += (
            coordinates[index] * coordinates[(index + shift) % 3].conjugate()
        )
    constant, linear, quadratic = coefficients
    return constant - quadratic, linear - quadratic


def squared_magnitude(value):
    return int(value.real)**2 + int(value.imag)**2


def intensity(coordinates, shift, clock):
    constant, linear = overlap(coordinates, shift, clock)
    cross = constant.conjugate() * linear
    if cross.imag != 0:
        raise ArithmeticError("This checker uses only the real cross-term cases")
    return squared_magnitude(constant) + squared_magnitude(linear) - int(cross.real)


def defect(coordinates):
    excess = sum(intensity(coordinates, shift, 0) - 9 for shift in (1, 2))
    twice_cosine_numerator = sum(
        (2 if clock == 0 else -1) * (intensity(coordinates, shift, clock) - 9)
        for shift, clock in product((1, 2), range(3))
    )
    direct = sum(squared_magnitude(overlap(coordinates, -2 * index, 0)[0]
                                   - 3 * coordinates[index]**2)
                 for index in (1, 2))
    if direct != excess + twice_cosine_numerator:
        raise ArithmeticError("Squared-error identity failed")
    return direct


def main():
    coordinates = (2j, -1j, -1j)
    for shift, clock in product(range(3), repeat=2):
        expected = 36 if (shift, clock) == (0, 0) else 9
        if intensity(coordinates, shift, clock) != expected:
            raise ArithmeticError(f"Unexpected squared overlap for {(shift, clock)}")
    for index in (1, 2):
        if overlap(coordinates, -2 * index, 0) != (-3, 0):
            raise ArithmeticError(f"Unexpected X-overlap at index {index}")
    print("Dimension 3, v = i(2,-1,-1): nine squared Weyl overlaps and both X-overlap identities verified exactly.")
    for vector, expected in ((coordinates, 0), ((2j, 1, -1), 64)):
        if defect(vector) != expected:
            raise ArithmeticError(f"Unexpected squared error for {vector}")
    print("Dimension 3: the squared-error identity gives 0 for i(2,-1,-1) and 64 for (2i,1,-1).")


if __name__ == "__main__":
    main()

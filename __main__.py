import math

def validate(qty, val):
    if isinstance(val, bool) or not isinstance(val, (int, float)):
        raise TypeError(f"{qty} must be a number")
    if not math.isfinite(val):
        raise ValueError(f"{qty} must be finite")
    if val <= 0:
        raise ValueError(f"{qty} must be greater than zero")

MAX_VOL = 1000000
MAX_DIM = 150
MAX_MAS = 20


def sort(width, height, length, mass):
    validate("width", width)
    validate("height", height)
    validate("length", length)
    validate("mass", mass)

    bulky = int((width * height * length) >= MAX_VOL or max(width, height, length) >= MAX_DIM)
    heavy = int(mass >= MAX_MAS)

    return ["STANDARD", "SPECIAL", "REJECTED"][bulky + heavy]



if __name__ == "__main__":
    assert sort(1, 1, 1, 1) == "STANDARD"
    assert sort(1, 1, 1, 19) == "STANDARD"
    assert sort(1, 1, 1, 20) == "SPECIAL"
    assert sort(1, 1, 1, 21) == "SPECIAL"
    assert sort(1, 1, 1, 10000) == "SPECIAL"

    assert sort(99, 99, 99, 1) == "STANDARD"
    assert sort(99, 99, 99, 19) == "STANDARD"
    assert sort(99, 99, 99, 20) == "SPECIAL"
    assert sort(99, 99, 99, 21) == "SPECIAL"
    assert sort(99, 99, 99, 10000) == "SPECIAL"

    assert sort(100, 100, 100, 1) == "SPECIAL"
    assert sort(100, 100, 100, 19) == "SPECIAL"
    assert sort(100, 100, 100, 20) == "REJECTED"
    assert sort(100, 100, 100, 21) == "REJECTED"
    assert sort(100, 100, 100, 10000) == "REJECTED"

    assert sort(101, 101, 101, 1) == "SPECIAL"
    assert sort(101, 101, 101, 19) == "SPECIAL"
    assert sort(101, 101, 101, 20) == "REJECTED"
    assert sort(101, 101, 101, 21) == "REJECTED"
    assert sort(101, 101, 101, 10000) == "REJECTED"

    assert sort(1, 1, 149, 1) == "STANDARD"
    assert sort(1, 1, 149, 19) == "STANDARD"
    assert sort(1, 1, 149, 20) == "SPECIAL"
    assert sort(1, 1, 149, 21) == "SPECIAL"
    assert sort(1, 1, 149, 10000) == "SPECIAL"

    assert sort(1, 1, 150, 1) == "SPECIAL"
    assert sort(1, 1, 150, 19) == "SPECIAL"
    assert sort(1, 1, 150, 20) == "REJECTED"
    assert sort(1, 1, 150, 21) == "REJECTED"
    assert sort(1, 1, 150, 10000) == "REJECTED"

    assert sort(1, 1, 151, 1) == "SPECIAL"
    assert sort(1, 1, 151, 19) == "SPECIAL"
    assert sort(1, 1, 151, 20) == "REJECTED"
    assert sort(1, 1, 151, 21) == "REJECTED"
    assert sort(1, 1, 151, 10000) == "REJECTED"

    assert sort(1, 149, 1, 1) == "STANDARD"
    assert sort(1, 149, 1, 19) == "STANDARD"
    assert sort(1, 149, 1, 20) == "SPECIAL"
    assert sort(1, 149, 1, 21) == "SPECIAL"
    assert sort(1, 149, 1, 10000) == "SPECIAL"

    assert sort(1, 150, 1, 1) == "SPECIAL"
    assert sort(1, 150, 1, 19) == "SPECIAL"
    assert sort(1, 150, 1, 20) == "REJECTED"
    assert sort(1, 150, 1, 21) == "REJECTED"
    assert sort(1, 150, 1, 10000) == "REJECTED"

    assert sort(1, 151, 1, 1) == "SPECIAL"
    assert sort(1, 151, 1, 19) == "SPECIAL"
    assert sort(1, 151, 1, 20) == "REJECTED"
    assert sort(1, 151, 1, 21) == "REJECTED"
    assert sort(1, 151, 1, 10000) == "REJECTED"

    assert sort(149, 1, 1, 1) == "STANDARD"
    assert sort(149, 1, 1, 19) == "STANDARD"
    assert sort(149, 1, 1, 20) == "SPECIAL"
    assert sort(149, 1, 1, 21) == "SPECIAL"
    assert sort(149, 1, 1, 10000) == "SPECIAL"

    assert sort(150, 1, 1, 1) == "SPECIAL"
    assert sort(150, 1, 1, 19) == "SPECIAL"
    assert sort(150, 1, 1, 20) == "REJECTED"
    assert sort(150, 1, 1, 21) == "REJECTED"
    assert sort(150, 1, 1, 10000) == "REJECTED"

    assert sort(151, 1, 1, 1) == "SPECIAL"
    assert sort(151, 1, 1, 19) == "SPECIAL"
    assert sort(151, 1, 1, 20) == "REJECTED"
    assert sort(151, 1, 1, 21) == "REJECTED"
    assert sort(151, 1, 1, 10000) == "REJECTED"

    def assert_raises(exc, fn, *args):
        try:
            fn(*args)
        except exc:
            return
        except Exception as e:
            raise AssertionError(f"Expected {exc.__name__}, got {type(e).__name__}") from e
        raise AssertionError(f"Expected {exc.__name__}")

    assert_raises(ValueError, sort, 0, 1, 1, 1)
    assert_raises(ValueError, sort, 1, 0, 1, 1)
    assert_raises(ValueError, sort, 1, 1, 0, 1)
    assert_raises(ValueError, sort, 1, 1, 1, 0)

    assert_raises(ValueError, sort, -1, 1, 1, 1)
    assert_raises(ValueError, sort, 1, -1, 1, 1)
    assert_raises(ValueError, sort, 1, 1, -1, 1)
    assert_raises(ValueError, sort, 1, 1, 1, -1)

    assert_raises(TypeError, sort, "1", 1, 1, 1)
    assert_raises(TypeError, sort, 1, "1", 1, 1)
    assert_raises(TypeError, sort, 1, 1, "1", 1)
    assert_raises(TypeError, sort, 1, 1, 1, "1")

    assert_raises(ValueError, sort, float("inf"), 1, 1, 1)
    assert_raises(ValueError, sort, 1, float("-inf"), 1, 1)
    assert_raises(ValueError, sort, 1, 1, float("nan"), 1)
    assert_raises(ValueError, sort, 1, 1, 1, float("nan"))

    assert_raises(TypeError, sort, True, 1, 1, 1)
    assert_raises(TypeError, sort, 1, True, 1, 1)
    assert_raises(TypeError, sort, 1, 1, True, 1)
    assert_raises(TypeError, sort, 1, 1, 1, True)

    assert_raises(TypeError, sort, False, 1, 1, 1)
    assert_raises(TypeError, sort, 1, False, 1, 1)
    assert_raises(TypeError, sort, 1, 1, False, 1)
    assert_raises(TypeError, sort, 1, 1, 1, False)

    print("All tests passed")
"""Split a restaurant bill. Small on purpose: the point is the pipeline around it."""

DEFAULT_TIP = 10


def split_bill(total, people, tip_percent=DEFAULT_TIP):
    """Return what each person pays, tip included, rounded to 2 decimals."""
    if people < 1:
        raise ValueError("people must be at least 1")
    if total < 0:
        raise ValueError("total cannot be negative")
    with_tip = total * (100 + tip_percent) / 100
    return round(with_tip / people, 2)


if __name__ == "__main__":
    print("Each person pays:", split_bill(120, 4))

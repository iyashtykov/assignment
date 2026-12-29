def add_tariff(price, percent):
    return price + price * percent // 100


def wall_height(rows, brick):
    return rows * brick


def golf_score(strokes, mulligans):
    # Mulligans do not count. They never count.
    return strokes - mulligans


def ten_feet_higher(height):
    # Wrong on purpose: the wall did not get higher. Must be height + 10
    return height

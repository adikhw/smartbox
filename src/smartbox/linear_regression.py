def predict(w, b, x):
    return w * x + b


def mse(w, b, xs, ys):
    total = 0
    for x, y in zip(xs, ys):
        diff = predict(w, b, x) - y
        total = total + diff * diff
    return total / len(xs)


def gradients(w, b, xs, ys):
    total_w = 0
    total_b = 0

    for x, y in zip(xs, ys):
        diff = predict(w, b, x) - y
        total_w = total_w + diff * x
        total_b = total_b + diff

    n = len(xs)
    return ((2 / n) * total_w, (2 / n) * total_b)
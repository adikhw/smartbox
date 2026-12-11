"""
x       = input
y       = actual value
xs      = inputs
ys      = actual values
w       = weight
b       = bias
n       = number of data
lr      = learning rate
mean    = average 
num     = numerator
den     = denominator
"""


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


def step(w, b, xs, ys, lr):
    (gradient_w, gradient_b) = gradients(w, b, xs, ys)
    new_w = w - lr * gradient_w
    new_b = b - lr * gradient_b

    return (new_w, new_b)


def fit_exact(xs, ys):
    n = len(xs)
    mean_x = sum(xs) / n
    mean_y = sum(ys) / n

    num = 0
    den = 0
    for x, y in zip(xs, ys):
        num = num + (x - mean_x) * (y - mean_y)
        den = den + (x - mean_x) * (x - mean_x)

    w = num / den
    b = mean_y - w * mean_x
    return (w, b)
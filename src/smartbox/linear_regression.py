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


HOURS = [1, 2, 3, 4, 5, 6, 7, 8]
SCORES = [52, 55, 61, 64, 70, 73, 78, 82]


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


def fit_gradient_descent(xs, ys, lr=0.01, steps=10000):
    w = 0
    b = 0
    history = [mse(w, b, xs, ys)]

    for _ in range(steps):
        (w, b) = step(w, b, xs, ys, lr)

        history.append(mse(w, b, xs, ys))
    return (w, b, history) 


def run():
    print("Hours -> Score")
    for hour, score in zip(HOURS, SCORES):
        print(f"{hour} -> {score}")

    (w, b, history) = fit_gradient_descent(HOURS, SCORES)
    for i in range(0, 10001, 1000):
        print(f"step {i} | loss={history[i]:.3f}")

    (exact_w, exact_b) = fit_exact(HOURS, SCORES)
    print(f"Gradient descent    : w={w}, b={b}")
    print(f"Exact solution      : w={exact_w}, b={exact_b}")

    while True:
        text = input("Hours studied (q to quit): ").lower().strip()
        if text == "q":
            break
        try:
            hours = float(text)
        except ValueError:
            print("Error: please enter a number or q")
            continue
        print(f"Predicted score: {predict(w, b, hours):.2f}")
import math

import pytest

from smartbox.linear_regression import (
    HOURS,
    SCORES,
    fit_exact,
    fit_gradient_descent,
    gradients,
    mse,
    predict,
    step,
)


def test_predict():
    assert predict(2, 1, 3) == 7


def test_mse_perfect_data():
    assert mse(2, 1, [1, 2, 3], [3, 5, 7]) == pytest.approx(0)


def test_mse_from_zero():
    assert mse(0, 0, HOURS, SCORES) == pytest.approx(4572.875)


def test_gradients_from_zero():
    assert gradients(0, 0, HOURS, SCORES) == pytest.approx((-647.75, -133.75))


def test_step_moves_parameters_and_lowers_loss():
    w, b = step(0, 0, HOURS, SCORES, 0.01)

    assert (w, b) == pytest.approx((6.4775, 1.3375))
    assert mse(w, b, HOURS, SCORES) == pytest.approx(1347.9, abs=0.1)


def test_fit_exact():
    assert fit_exact(HOURS, SCORES) == pytest.approx((4.369048, 47.214286), abs=1e-5)


def test_gradient_descent_matches_exact():
    w, b, _ = fit_gradient_descent(HOURS, SCORES, 0.01, 10000)

    assert (w, b) == pytest.approx(fit_exact(HOURS, SCORES), abs=0.01)


def test_history_never_goes_up():
    _, _, history = fit_gradient_descent(HOURS, SCORES, 0.01, 10000)

    assert len(history) == 10001
    assert history[0] == pytest.approx(4572.875)
    # tiny tolerance for floating point noise once the loss stops moving
    assert all(new <= old + 1e-9 for old, new in zip(history, history[1:]))


def test_gradient_descent_perfect_line():
    xs = list(range(1, 9))
    ys = [2 * x + 1 for x in xs]

    w, b, _ = fit_gradient_descent(xs, ys)

    assert (w, b) == pytest.approx((2, 1), abs=0.01)


def test_large_learning_rate_diverges():
    _, _, history = fit_gradient_descent(HOURS, SCORES, 0.1, 50)

    assert not math.isfinite(history[-1]) or history[-1] > history[0]


def test_constant_y():
    xs = list(range(1, 9))
    ys = [10] * len(xs)

    assert fit_exact(xs, ys) == pytest.approx((0, 10))

    w, b, _ = fit_gradient_descent(xs, ys)

    assert (w, b) == pytest.approx((0, 10), abs=0.01)
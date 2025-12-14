import matplotlib.pyplot as plt
from decimal import Decimal

CACLULATION_DEPTH = 10000
NUMBERS_PER_R = 100
X0_STEP = 0.1
# Сколько значений функции рекурентно посчитаем
CACLULATION_DEPTH_CYCLE = 50000

# С какого n будем считать, что функция стабилизировалась
# и что можно искать цикл
STABILITY_THRESHOLD = 40000

EPSILON_FOR_R = 1e-6
EPSILON_FOR_EQUALITY = 1e-6


def g(r: float | Decimal, x: float | Decimal) -> float | Decimal:
    return r * x * (1 - x) * (2 - x)


def print_bifurcation_graph(func: callable, r_min: float, r_max: float,
                            r_step: float) -> None:
    """Функция, которая строит бифуркационную диаграмму
    для заданного диапазона r.

    Args:
        func (float): Функция, которая вычисляет x_n по x_{n-1}
        r_min (float): Минимальное значение r
        r_max (float): Максимальное значение r
        r_step (float): Шаг r.
    """
    r_graph_list = []
    x_graph_list = []
    r = r_min
    while r <= r_max:
        x0 = X0_STEP
        while x0 < 1:
            x_list = []
            x = x0
            for i in range(CACLULATION_DEPTH):
                x_list.append(x)
                x = func(r, x)

            for i in range(NUMBERS_PER_R):
                x_list.append(x)
                r_graph_list.append(r)
                x_graph_list.append(x)
                x = func(r, x)

            x0 += X0_STEP
        r += r_step
    plt.figure(figsize=(12, 8))
    plt.scatter(r_graph_list, x_graph_list, s=0.1, c='black', marker='.')
    plt.title(f'Бифуркационная диаграмма для {func.__name__} при r от {r_min} до {r_max}')
    plt.show()


def calculate_stable_x(x0: float, r: float, func: callable) -> float:
    """Функция, которая находит значение в последовательности,
    после того, как она стабилизировалась.

    Args:
        x0 (Decimal): Начальное значение x0
        r (Decimal): Начальное значение r
        func (callable): Функция, которая вычисляет x_n по x_{n-1}

    Returns:
        float: значение в последовательности,
        после того, как она стабилизировалась.
    """

    prev = x0
    for i in range(CACLULATION_DEPTH):
        prev = func(r, prev)
    return prev


def binary_search_for_r_range(x0: float, r_min: float, r_max: float,
                              func: callable) -> float:
    """Функция, которая ищет максимальный r,
    при котором x* = 0 - устойчивая точка.

    Args:
        x0 (float): Начальное значение x0
        r_min (float): Минимальное значение r
        r_max (float): Максимальное значение r
        func (float): Функция, которая вычисляет x_n по x_{n-1}        

    Returns:
        float: Найденное значение r.
    """

    r_left = r_min
    r_right = r_max
    
    x = calculate_stable_x(x0, (r_left + r_right) / 2, func)
    x_eps = calculate_stable_x(x0, (r_left + r_right) / 2 + EPSILON_FOR_R, func)
    while not (abs(x) < EPSILON_FOR_EQUALITY and
               abs(x_eps) > EPSILON_FOR_EQUALITY):
        if abs(x) > EPSILON_FOR_EQUALITY:
            r_right = (r_left + r_right) / 2
        else:
            r_left = (r_left + r_right) / 2
        x = calculate_stable_x(x0, (r_left + r_right) / 2, func)
        x_eps = calculate_stable_x(x0, (r_left + r_right) / 2 + EPSILON_FOR_R,
                                   func)

    return (r_left + r_right) / 2


print(f'Верхняя граница для r: {binary_search_for_r_range(0.5, 0, 3**1.5 / 2, g)}')

print_bifurcation_graph(g, 0, 3**1.5 / 2, 0.005)

print_bifurcation_graph(g, 2.4, 2.6, 0.0005)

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


def f(r: float | Decimal, x: float | Decimal) -> float | Decimal:
    return r * x * (1 - x)


def show_Lamereys_staircase(x0: float, eps: float, r: float, func: callable,
                            iters: int = 100) -> None:
    """Функция для построения двух траекторий лестницы Ламерея, для заданных r,
    x0 и eps (y = x0 + eps).

    Args:
        x0 (float): Начальное значение x0
        eps (float): Начальное значение epsilon
        r (float): Начальное значение r
        func (callable): Функция, которая вычисляет x_n
        iters (int): Количество итераций для построения лестницы
    """

    x = x0
    for i in range(iters):
        y = func(r, x)
        if i == 0:
            plt.plot([x, x], [0, y], color='black')
        else:
            plt.plot([x, x], [x, y], color='black')
        plt.plot([x, y], [y, y], color='black')
        x = y

    x = x0 + eps
    for i in range(iters):
        y = func(r, x)
        if i == 0:
            plt.plot([x, x], [0, y], color='red')
        else:
            plt.plot([x, x], [x, y], color='red')
        plt.plot([x, y], [y, y], color='red')
        x = y

    x_list = []
    y_list = []

    for x in range(0, 1001):
        x_list.append(x / 1000)
        y_list.append(func(r, x / 1000))

    plt.plot(x_list, y_list)
    plt.title(f'Лестница Ламерея для {func.__name__} при x0={x0}, yo={x0 + eps} r={r}')
    plt.show()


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


def calculate_cycle(x0: Decimal, r: Decimal, func: callable) -> int:
    """Функция, которая ищет длину цикла в последовательности значений
    функции.
    Используем decimal для точной работы с дробями.

    Args:
        x0 (Decimal): Начальное значение x0
        r (Decimal): Начальное значение r
        func (callable): Функция, которая вычисляет x_n по x_{n-1}

    Returns:
        int: Найденная длина цикла или -1, если не удалось найти цикл
    """
    y_list = []

    prev = x0

    for i in range(CACLULATION_DEPTH_CYCLE):
        new = func(r, prev)
        y_list.append(new)
        prev = new

    x1 = y_list[STABILITY_THRESHOLD]
    cycle_length = 1
    for i in range(STABILITY_THRESHOLD + 1, CACLULATION_DEPTH_CYCLE):
        if y_list[i] == x1:
            return cycle_length
        cycle_length += 1

    return -1


def binary_search_for_cycle(cycle_length: int, func: callable,
                            r_min: Decimal, r_max: Decimal,
                            x0: Decimal) -> float:
    """Функция, которая ищет r для заданной длины цикла,
    используя двоичный поиск.
    Используем decimal для точной работы с дробями.

    Args:
        cycle_length (int): искомая длина цикла
        func (callable): Функция, которая вычисляет x_n по x_{n-1}
        r_min (Decimal): Минимальное значение r
        r_max (Decimal): Максимальное значение r
        x0 (Decimal): Начальное значение x0

    Returns:
        float: Найденное значение r.
    """
    r_left = r_min
    r_right = r_max
    
    cycle_length_test = calculate_cycle(x0, (r_left + r_right) / 2, func)
    while cycle_length_test != cycle_length:
        if cycle_length_test > cycle_length:
            r_right = (r_left + r_right) / 2
        else:
            r_left = (r_left + r_right) / 2
        cycle_length_test = calculate_cycle(x0, (r_left + r_right) / 2, f)

    return float((r_left + r_right) / 2)


show_Lamereys_staircase(0.2, 0.001, 4, f, iters=15)

print_bifurcation_graph(f, 0, 4, 0.01)

print_bifurcation_graph(f, 3.54, 3.58, 0.0001)

print_bifurcation_graph(f, 3.82, 3.86, 0.0002)

print(f'r for cycle_length = 3: {binary_search_for_cycle(3, f, Decimal('3.83'),
                                                         Decimal('3.84'),
                                                         Decimal('0.5'))}')
print(f'r for cycle_length = 6: {binary_search_for_cycle(6, f, Decimal('3.83'),
                                                         Decimal('3.84'),
                                                         Decimal('0.5'))}')

print_bifurcation_graph(f, 3.738, 3.74, 0.00002)

print(f'r for cycle_length = 5: {binary_search_for_cycle(5, f, Decimal('3.738'),
                                                         Decimal('3.74'),
                                                         Decimal('0.5'))}')

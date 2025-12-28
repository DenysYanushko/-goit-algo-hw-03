import matplotlib.pyplot as plt
import math


def koch_curve(p1, p2, level):
    """
    Рекурсивно будує криву Коха між точками p1 і p2.
    Точки задаються як комплексні числа.
    """
    if level == 0:
        return [p1, p2]

    # вектор від p1 до p2
    v = (p2 - p1) / 3

    pA = p1
    pB = p1 + v
    pD = p1 + 2 * v
    pE = p2

    # ПОВОРОТ НА -60 ГРАДУСІВ (НАЗОВНІ)
    angle = -math.pi / 3
    pC = pB + v * complex(math.cos(angle), math.sin(angle))

    return (
        koch_curve(pA, pB, level - 1)[:-1]
        + koch_curve(pB, pC, level - 1)[:-1]
        + koch_curve(pC, pD, level - 1)[:-1]
        + koch_curve(pD, pE, level - 1)
    )


def draw_koch_snowflake(level):
    """
    Малює сніжинку Коха з трьох кривих Коха
    """
    # рівносторонній трикутник
    p1 = complex(0, 0)
    p2 = complex(1, 0)
    p3 = complex(0.5, math.sqrt(3) / 2)

    points = (
        koch_curve(p1, p2, level)[:-1]
        + koch_curve(p2, p3, level)[:-1]
        + koch_curve(p3, p1, level)
    )

    x = [p.real for p in points]
    y = [p.imag for p in points]

    plt.figure(figsize=(6, 6))
    plt.plot(x, y, color="blue")
    plt.axis("equal")
    plt.axis("off")
    plt.show()


if __name__ == "__main__":
    level = int(input("Введіть рівень рекурсії (0–4): "))
    draw_koch_snowflake(level)

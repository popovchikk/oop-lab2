# --- Matrix (функции) ---
from typing import List, Union

Number = Union[int, float]
Matrix = List[List[float]]  # матрица = список списков

# --- create --- валидация
def matrix_create(data: List[List[Number]]) -> Matrix:
    if not data or not data[0]:
        raise ValueError("матрица не может быть пустой")
    rows, cols = len(data), len(data[0])
    if any(len(row) != cols for row in data):
        raise ValueError("все строки должны быть одинаковой длины")
    return [[float(x) for x in row] for row in data]

# --- add --- A + B
def matrix_add(a: Matrix, b: Matrix) -> Matrix:
    if len(a) != len(b) or len(a[0]) != len(b[0]):
        raise ValueError("размеры не совпадают")
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]

# --- mul --- A * B или A * k
def matrix_mul(a: Matrix, b: Union[Matrix, Number]) -> Matrix:
    if isinstance(b, (int, float)):
        return [[a[i][j] * b for j in range(len(a[0]))] for i in range(len(a))]

    if len(a[0]) != len(b):
        raise ValueError("несовместимые размеры")

    return [
        [
            sum(a[i][k] * b[k][j] for k in range(len(a[0])))
            for j in range(len(b[0]))
        ]
        for i in range(len(a))
    ]

# --- transpose --- A^T
def matrix_transpose(a: Matrix) -> Matrix:
    return [[a[i][j] for i in range(len(a))] for j in range(len(a[0]))]


# --- демо (как в ТЗ) ---
if __name__ == "__main__":
    m1 = matrix_create([[1, 2], [2, 3]])
    m2 = matrix_create([[2, 5], [7, 9]])
    m3 = matrix_add(m1, m2)
    m4 = matrix_mul(m1, m2)
    m5 = matrix_transpose(m1)

    print("m1:", m1)
    print("m2:", m2)
    print("m1 + m2 = m3:", m3)
    print("m1 * m2 = m4:", m4)
    print("m1^T = m5:", m5)

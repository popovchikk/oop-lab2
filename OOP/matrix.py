# --- Matrix (OOP) ---
from typing import List, Union

Number = Union[int, float]

class Matrix:
    # --- init --- из списка списков
    def __init__(self, data: List[List[Number]]) -> None:
        if not data or not data[0]:
            raise ValueError("матрица не может быть пустой")
        self.rows = len(data)
        self.cols = len(data[0])
        if any(len(row) != self.cols for row in data):
            raise ValueError("все строки должны быть одинаковой длины")
        self._data = [[float(x) for x in row] for row in data]
    # --- add --- m1 + m2
    def __add__(self, other: 'Matrix') -> 'Matrix':
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("размеры матриц не совпадают")
        res = [
            [self._data[i][j] + other._data[i][j] for j in range(self.cols)]
            for i in range(self.rows)
        ]
        return Matrix(res)

    # --- mul --- m1 * m2 (матричное) или m1 * скаляр
    def __mul__(self, other):
        if isinstance(other, (int, float)):
            # умножение на скаляр
            res = [[self._data[i][j] * other for j in range(self.cols)] for i in range(self.rows)]
            return Matrix(res)
        elif isinstance(other, Matrix):
            # умножение матриц
            if self.cols != other.rows:
                raise ValueError("число столбцов первой != числу строк второй")
            res = [
                [
                    sum(self._data[i][k] * other._data[k][j] for k in range(self.cols))
                    for j in range(other.cols)
                ]
                for i in range(self.rows)
            ]
            return Matrix(res)
        return NotImplemented

    # --- rmul --- скаляр * m1
    def __rmul__(self, other: Number) -> 'Matrix':
        return self.__mul__(other)

    # --- transpose --- транспонирование
    def transpose(self) -> 'Matrix':
        res = [[self._data[i][j] for i in range(self.rows)] for j in range(self.cols)]
        return Matrix(res)

    # --- str --- для print
    def __str__(self) -> str:
        return "\n".join(" ".join(f"{x:6.2f}" for x in row) for row in self._data)


# --- демо (как в ТЗ) ---
if __name__ == "__main__":
    m1 = Matrix([[1, 2], [2, 3]])
    m2 = Matrix([[2, 5], [7, 9]])
    m3 = m1 + m2
    m4 = m1 * m2
    m5 = m1.transpose()

    print("m1:")
    print(m1)
    print("\nm2:")
    print(m2)
    print("\nm1 + m2 = m3:")
    print(m3)
    print("\nm1 * m2 = m4:")
    print(m4)
    print("\nm1^T = m5:")
    print(m5)
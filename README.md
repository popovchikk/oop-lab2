# Лабораторная работа №2 — Матрицы

Реализованы базовые операции с матрицами:
- сложение (`+`, `matrix_add`)
- умножение матриц (`*`, `matrix_mul`)
- умножение на скаляр (`5 * m`, `matrix_mul(m, 5)`)
- транспонирование (`.transpose()`, `matrix_transpose`)

Два стиля:
- `OOP/matrix.py` — ООП (переопределение операторов)
- `FUNCTIONAL/matrix.py` — функциональный (функции)

Запуск:
```bash
python OOP/matrix.py
python FUNCTIONAL/matrix.py
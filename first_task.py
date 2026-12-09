#Task: 8 kyu Square(n) Sum

Завершите функцию суммы квадратов так, чтобы она возводила в квадрат каждое переданное в нее число, а затем суммировала результаты вместе.

Например, для [1, 2, 2] должно вернуться 9 потому что 1^2 + 2^2 + 2^2 = 9.



#My solution is:

def square_num(numbers):
    squares = []
    for num in numbers:
        square = num ** 2
        squares.append(square)
    return sum(squares)

print(square_num([1, 2, 2]))


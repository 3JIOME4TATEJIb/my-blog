#Task: 8 kyu Square(n) Sum


#My solution is:

def square_num(numbers):
    squares = []
    for num in numbers:
        square = num ** 2
        squares.append(square)
    return sum(squares)

print(square_num([1, 2, 2]))


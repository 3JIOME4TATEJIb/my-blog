#-------------------1-----------------
#Task: 8 kyu Square(n) Sum

#Завершите функцию суммы квадратов так, чтобы она возводила в квадрат каждое переданное в нее число, а затем суммировала результаты вместе.

#Например, для [1, 2, 2] должно вернуться 9 потому что 1^2 + 2^2 + 2^2 = 9.



#My solution is:

def square_num(numbers):
    squares = []
    for num in numbers:
        square = num ** 2
        squares.append(square)
    return sum(squares)

print(square_num([1, 2, 2]))



#------------------2--------------------



"""
8 kyu
Remove First and Last Character
"""

def remove_char(s):
    if len(s) == 2:
        s = ''
        return s
    elif len(s) < 2:
        return
    else:
        letters = list(s)
        del letters[0]
        del letters[-1]
        new_word = ''
        for letter in letters:
            new_word += letter
        return new_word

            
print(remove_char('xuz'))    

#РЕШЕНИЯ С САЙТА: 

"""

#1
def remove_char(s):
    return s[1 : -1]

#2

def remove_char(s):
    return '' if len(s) <= 2 else s[1:-1]

#3    

def remove_char(s):
    s = list(s)
    s.pop()
    s.pop(0)
    return ''.join(s)

"""

#Автотест с сайта (неважно, но любоптыно): 

"""

import codewars_test as test
from solution import remove_char

@test.describe("Fixed Tests")
def basic_tests():
    @test.it('Basic Test Cases')
    def basic_test_cases():
        test.assert_equals(remove_char('eloquent'), 'loquen')
        test.assert_equals(remove_char('country'), 'ountr')
        test.assert_equals(remove_char('person'), 'erso')
        test.assert_equals(remove_char('place'), 'lac')
        test.assert_equals(remove_char('ok'), '')
        test.assert_equals(remove_char('ooopsss'), 'oopss')

"""

#-------------------3----------------


#наброски

"""
def smash(words):
    seq = ''
    for element in words:
        seq += element + ' '
    return seq

print(smash(['dima', 'lose', 'life']))
"""

#1 условие: множество слов должно разделяться пробелом при вводе
#2 условие: на пустую последовательность должна выводиться пустая строка
#3 условие: на одно слово должно выводиться слово

"""
words = input("Enter some words: ").strip()
ch_words = words.split(' ')
print(ch_words)
new_str = ''
for word in ch_words:
    word += ' '
    new_str += word
print(new_str)
"""


#ЗАЕБИСЬ НО
"""
def smash(words):
    #если вводится строка
    ch_words = words.split()
    new_str = ''
    for word in ch_words:
        word += ' '
        new_str += word
    return new_str

res = smash(input("Enter some words with space: ").strip())
print(res)

"""

#Финальная версия: зеленый

def smash(words):
    new_list = []
    for word in words:
        new_word = word.strip()
        new_list.append(new_word)
    new_str = " ".join(new_list)
    return new_str

res = smash(['I', 'hate', 'myself'])
print(res)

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

import sys
sys.path.insert(0, '')
from misc import aoc_utilities as aocu

puzzle = aocu.get_puzzle(__file__)
examples = puzzle.examples #returns list of Example objects
input_data = puzzle.input_data #returns string of input data

data = examples[0].input_data
#data = input_data

data = data.split("\n")

from math import sqrt


def parse_parameters(data):
    seed = data[0].split(" ")[1]
    password_start = int(data[1].split(" ")[2])
    password_length = int(data[2].split(" ")[2])

    return seed, password_start, password_length

def triangle(n):
    return (n * (n + 1)) // 2

def untriangle(n):
    return sqrt(8 * n + 1) - 1 // 2

def solution_a():
    seed, start, length = parse_parameters(data)

    password = seed
    i = 1
    while len(password) < start + length:
        password += password[i - 1 : 2 * i - 1][::-1]
        i += 1

    return password[start - 1 : start + length - 1]

def solution_b():
    seed, start, length = parse_parameters(data)
    start += 100_000_000_000_000 # 100 trillion

    #                  VV our password (start = 14, length = 2)
    # 00000 1 23 456 7890
    # abcde a cd edc caed
    # 00000 1 22 333 4444
    #   ^
    # seed length = 5
    #
    # indices are 14 and 15
    # 14 - 5 = 9
    # 9 = 6 - 3
    # 
        

    password = seed
    i = 1
    while len(password) < start + length:
        password = password[i:] + password[i - 1 : 2 * i - 1][::-1]
        i += 1

    return password[start - 1 : start + length - 1]

print(solution_b())
#puzzle.answer_a = solution_a()
#puzzle.answer_b = solution_b()


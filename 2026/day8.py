import sys
sys.path.insert(0, '')
from misc import aoc_utilities as aocu

puzzle = aocu.get_puzzle(__file__)
examples = puzzle.examples #returns list of Example objects
input_data = puzzle.input_data #returns string of input data

data = examples[0].input_data
data = input_data

data = data.split("\n")

from math import isqrt


def parse_parameters(data):
    seed = data[0].split(" ")[1]
    password_start = int(data[1].split(" ")[2])
    password_length = int(data[2].split(" ")[2])

    return seed, password_start, password_length

def triangle(n):
    return (n * (n + 1)) // 2

def untriangle(n):
    return (isqrt(8 * n + 1) - 1) // 2

def solution_a():
    seed, start, length = parse_parameters(data)

    password = ""

    n = len(seed)
    for i in range(start - 1, start + length - 1):
        while i >= n:
            t = untriangle(i - n)
            r = i - n - triangle(t)
            
            i = 2 * t - r
        password += seed[i]

    return password

def solution_b():
    seed, start, length = parse_parameters(data)
    start += 100_000_000_000_000 # 100 trillion

    password = ""

    n = len(seed)
    for i in range(start - 1, start + length - 1):
        while i >= n:
            t = untriangle(i - n)
            r = i - n - triangle(t)
            
            i = 2 * t - r
        password += seed[i]

    return password

print(solution_b())
#puzzle.answer_a = solution_a()
puzzle.answer_b = solution_b()


import sys
sys.path.insert(0, '')
from misc import aoc_utilities as aocu

puzzle = aocu.get_puzzle(__file__)
examples = puzzle.examples #returns list of Example objects
input_data = puzzle.input_data #returns string of input data

data = examples[0].input_data
data = input_data

data = data.split("\n")
data = [(rotation[0], int(rotation[1:])) for rotation in data]

def solution_a():
    zeros = 0
    dial = 50
    for dir, deg in data:
        if dir == 'L':
            dial -= deg
        else:
            dial += deg
        dial %= 100
        if dial == 0:
            zeros += 1
    return zeros


def solution_b():
    zeros = 0
    dial = 50
    for dir, deg in data:
        zeros += deg // 100
        deg %= 100
        if dir == 'L':
            if dial <= deg and dial != 0:
                zeros += 1
            dial -= deg
        else:
            if (100 - dial) % 100 <= deg and dial != 0:
                zeros += 1
            dial += deg
        dial %= 100
    return zeros

print(solution_b())
#puzzle.answer_a = solution_a()
#puzzle.answer_b = solution_b()


import sys
sys.path.insert(0, '')
from misc import aoc_utilities as aocu

puzzle = aocu.get_puzzle(__file__)
examples = puzzle.examples #returns list of Example objects
input_data = puzzle.input_data #returns string of input data

#data = examples[0].input_data
data = input_data

data = [int(id) for id in data.split("\n")]

from math import prod

def count_ids(ids: list[int]) -> dict[int]:
    inventory = dict()
    for id in data:
        if id not in inventory:
            inventory[id] = 0
        inventory[id] += 1
    inventory = sorted(inventory, key=inventory.get)

    return inventory

def solution_a():
    inventory = count_ids(data)

    result = prod(inventory[-3:])
    return result

def solution_b():
    inventory = count_ids(data)

    result = prod(inventory[:3])
    return result

print(solution_b())
#puzzle.answer_a = solution_a()
puzzle.answer_b = solution_b()


import sys
sys.path.insert(0, '')
from misc import aoc_utilities as aocu

puzzle = aocu.get_puzzle(__file__)
examples = puzzle.examples #returns list of Example objects
input_data = puzzle.input_data #returns string of input data

examples = [examples[0],
            aocu.Example("rro??\n?g\n?g???\n??r?????\n??g?\n??\nyy?v?o\n???v\nb?g??\n?y??v?or\n????r?o\n??\n?????\n?r??v?r")]

data = examples[1].input_data
data = input_data

data = data.split("\n")

def find_printing_cost(barcode):
    symbols = set(barcode) - {'?'}

    min_size = max(1, len(symbols))
    max_size = len(barcode)

    cost = max_size
    for size in range(min_size, max_size + 1):
        conflict = False
        possible_subcode = list("#" * size)

        for i, symbol in enumerate(barcode):
            if symbol == '?':
                continue

            position = i % size

            if possible_subcode[position] == "#":
                #if position is empty, fill it
                possible_subcode[position] = symbol
            elif possible_subcode[position] != symbol:
                #if position is full, but doesn't match current symbol, it's a conflict
                conflict = True
                break # stop searching after first conflict

        if not conflict:
            cost = size
            break # leave after finding the first (smallest) subcode

    return cost

def solution_a():
    barcodes = data

    total_cost = 0
    for barcode in barcodes:
        subcode_cost = find_printing_cost(barcode)
        total_cost += subcode_cost

    return total_cost

def solution_b():
    barcode = "".join(data)

    subcode_cost = find_printing_cost(barcode)

    return subcode_cost
    

print(solution_b())
#puzzle.answer_a = solution_a()
#puzzle.answer_b = solution_b()


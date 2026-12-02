import sys
sys.path.insert(0, '')
from misc import aoc_utilities as aocu

puzzle = aocu.get_puzzle(__file__)
examples = puzzle.examples #returns list of Example objects
input_data = puzzle.input_data #returns string of input data

# manual enumeration of examples
examples = [aocu.Example('roygbv'), 
            aocu.Example('vbgyor'), 
            aocu.Example('vvvvvv'), 
            aocu.Example('rybryb'), 
            aocu.Example('vrvbvg'), 
            aocu.Example('groovyyoyo'), 
            aocu.Example('roygbvroygbvroygbv')]

#data = examples[6].input_data
data = input_data

data = [x for x in data]


from collections import Counter

translation_table = {
    'r' : 0,
    'o' : 1,
    'y' : 2,
    'g' : 3,
    'b' : 4,
    'v' : 5
}
program = [translation_table[x] for x in data]

def solution_a():
    distance = 0
    current_waypoint = translation_table['r']
    for step in program:
        next_waypoint = step

        # note: (x - 1) % n + 1 produces numbers in the range 1 through n 
        #                       instead of 0 through (n-1)
        distance += ( (next_waypoint - current_waypoint - 1) % 6 ) + 1

        current_waypoint = next_waypoint

    return distance


def solution_b():
    def select_next(commands, current_waypoint):
        if commands[current_waypoint] > 0:
            commands[current_waypoint] -= 1
            return current_waypoint
        else:
            return select_next(commands, (current_waypoint - 1) % 6)
        
    commands = Counter(program)

    distance = 0
    current_waypoint = translation_table['r']
    while commands.total() > 0:
        next_waypoint = select_next(commands, current_waypoint)

        distance += ( (next_waypoint - current_waypoint - 1) % 6 ) + 1

        current_waypoint = next_waypoint

    return distance
    

print(solution_b())
#puzzle.answer_a = solution_a()
puzzle.answer_b = solution_b()


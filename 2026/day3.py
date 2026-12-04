import sys
sys.path.insert(0, '')
from misc import aoc_utilities as aocu

puzzle = aocu.get_puzzle(__file__)
examples = puzzle.examples #returns list of Example objects
input_data = puzzle.input_data #returns string of input data

examples = [aocu.Example("#...#\n.....\n.....\n.....\n#...#"),
            aocu.Example(".#..#\n.....\n.....\n.#..#\n....."),
            aocu.Example(".....\n.....\n.##..\n.##..\n....."),
            aocu.Example("#.###\n.##.#\n##.##\n.#.#.\n.##.#"),
            aocu.Example("#..#\n.##.\n.##.\n#..#"),
            aocu.Example("#...#\n.....\n..#.#\n.....\n#.#.#"),
            aocu.Example("#...#..\n......\n..#...#\n.......\n#...#..\n......\n..#...#"),
            aocu.Example(".##..\n.##.#\n.....\n#.##.\n..##."),
            aocu.Example("#.#.#\n.....\n#.#.#\n.....\n#.#.#"),
            aocu.Example("#####\n#####\n#####\n#####\n#####"),        
            aocu.Example(".#...\n....#\n.....\n#....\n...#."),
            aocu.Example("..#..\n.....\n#...#\n.....\n..#.."),
            aocu.Example("..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..")]

data = examples[-1].input_data
data = input_data

data = [[character for character in string] for string in data.split("\n")]


forest = [[(character == "#") for character in string] for string in data]

MAX_Y = len(forest)
MAX_X = len(forest[0])

def locate_trees(forest):
    trees = list()

    for y, row in enumerate(forest):
        for x, tree in enumerate(row):
            if tree:
                trees.append((x, y))

    return set(trees)


def solution_a():
    trees = locate_trees(forest)

    squares = 0
    for tree_x, tree_y in trees:        
        for look_distance in range(1, min(MAX_X - tree_x, MAX_Y - tree_y)):
            look_x = tree_x + look_distance
            look_y = tree_y + look_distance

            upper_right_tree = (look_x, tree_y)
            lower_left_tree  = (tree_x, look_y)
            lower_right_tree = (look_x, look_y)

            if {upper_right_tree, lower_left_tree, lower_right_tree} <= trees:
                squares += 1

    return squares


def solution_b():
    trees = locate_trees(forest)

    squares = 0
    for tree_x, tree_y in trees:
        for look_distance in range(1, max(MAX_X - tree_x, MAX_Y - tree_y)):
            look_x = tree_x + look_distance
            look_y = tree_y + look_distance

            for rotation_factor in range(look_distance):
                upper_right_tree = (look_x - rotation_factor,   tree_y + rotation_factor)
                lower_left_tree  = (tree_x - rotation_factor,   look_y - rotation_factor)
                lower_right_tree = (look_x - 2*rotation_factor, look_y)

                if {upper_right_tree, lower_left_tree, lower_right_tree} <= trees:
                    squares += 1

    return squares


print(solution_b())
#puzzle.answer_a = solution_a()
#puzzle.answer_b = solution_b()


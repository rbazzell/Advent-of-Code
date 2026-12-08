import sys
sys.path.insert(0, '')
from misc import aoc_utilities as aocu

puzzle = aocu.get_puzzle(__file__)
examples = puzzle.examples #returns list of Example objects
input_data = puzzle.input_data #returns string of input data

data = examples[0].input_data
data = input_data

data = data.split("\n")


import numpy as np
from scipy.linalg import lstsq, solve

class Equation:
    def __init__(self, lhs, rhs, op):
        self.lhs = lhs
        self.rhs = rhs
        self.op = op            

def parse_instructions(data, start):

    # step 1: make two-way associations between equations and the variables they contain
    equation_variable_index = dict()
    variable_equation_index = dict()
    for i, line in enumerate(data):
        equation_variable_index[i] = list()

        instruction = set(line.split(" ")) - {"is", "at", "from", "between", "and"}
        for variable in instruction:
            if "," in variable:
                continue
            equation_variable_index[i].append(variable)

            if variable not in variable_equation_index:
                variable_equation_index[variable] = list()
            variable_equation_index[variable].append(i)

    # step 2: bfs to find only the variables & equations relevant to this search 
    visited_variables = set()
    visited_equations = set()
    queue = [start]
    while queue:
        variable = queue.pop(0)
        visited_variables.add(variable)

        for equation in variable_equation_index[variable]:
            visited_equations.add(equation)
            for variable in equation_variable_index[equation]:
                if variable not in visited_variables:
                    queue.append(variable)

    # step 3: setup dictionary and helper function for import
    variable_order_index = { variable : index for index, variable in enumerate(visited_variables) }
    def get_variable_index(variable):
        if variable not in variable_order_index:
            variable_order_index[variable] = len(variable_order_index)
        return variable_order_index[variable]


    # step 4: build coefficient matrix and constant matrix

    n = len(visited_variables)
    m = len(visited_equations)
    equation_order_index = {
        equation: index for index, equation in enumerate(sorted(visited_equations))
    }

    A = np.zeros((m, n), dtype=int)
    b = np.zeros((m, 2), dtype=int)

    for e, equation in enumerate(data):
        if e not in visited_equations:
            continue
        row = equation_order_index[e]
        
        equation_parts = equation.split(" ")

        variable = equation_parts[0]
        v = get_variable_index(variable)

        match equation_parts[2]:
            case "at": # variable_name = (Vector)lhs + (Vector)rhs
                b[row] = [int(k) for k in equation_parts[-1].split(",")]
                A[row, v] = 1
            case "between": # 2 * variable_name = (str)lhs + (str)rhs
                b[row] = [0, 0]

                referenced_variable_1 = equation_parts[-3]
                referenced_variable_2 = equation_parts[-1]
                rv1 = get_variable_index(referenced_variable_1)
                rv2 = get_variable_index(referenced_variable_2)
                A[row, v]   = 2
                A[row, rv1] = -1
                A[row, rv2] = -1

            case _: #from   # variable_name = (Vector)lhs + (str)rhs
                b[row] = [int(k) for k in equation_parts[2].split(",")]

                referenced_variable_1 =  equation_parts[-1]
                rv1 = get_variable_index(referenced_variable_1)
                A[row, v] = 1
                A[row, rv1] = -1 
    return A, b, get_variable_index(start)


def solution_a():
    A, b, v = parse_instructions(data, "SHOVEL")
    x = np.rint(solve(A, b)).astype(int)

    shovel = x[v]

    return f"{shovel[0]},{shovel[1]}"


def solution_b():
    A, b, v = parse_instructions(data, "X")
    x = np.rint(lstsq(A, b)[0]).astype(int)

    x_marks_the_spot = x[v]


    return f"{x_marks_the_spot[0]},{x_marks_the_spot[1]}"

print(solution_b())
#puzzle.answer_a = solution_a()
puzzle.answer_b = solution_b()


import sys
sys.path.insert(0, '')
from misc import aoc_utilities as aocu

puzzle = aocu.get_puzzle(__file__)
examples = puzzle.examples #returns list of Example objects
input_data = puzzle.input_data #returns string of input data

data = examples[0].input_data
data = input_data

data = data.split("\n")


class Operation:
    all_operations = dict()

    def __init__(self, source, op, x=None, y=None, ref1=None, ref2=None):
        self.source = source
        self.op = op.__get__(self, type(self))
        self.x = x
        self.y = y
        self.ref1 = ref1
        self.ref2 = ref2

        if Operation.all_operations.get(source) is None:
            Operation.all_operations[source] = list()
        Operation.all_operations[source].append(self)

    def __str__(self):
        return f"{self.x},{self.y}"

    def execute(self):
        return self.op()

    def at(self):
        return (self.x, self.y)

    def distance_from(self):
        other = Operation.all_operations[self.ref1]

        for entry in other:
            try:
                other_x, other_y = other.execute()
            except AttributeError:
                continue


        self.x = other_x + self.x
        self.y = other_y + self.y
        self.op = self.at
        return self.at()
        

    def between(self):
        other1 = Operation.all_operations[self.ref1]
        other2 = Operation.all_operations[self.ref2]

        other1_x, other1_y = other1.execute()
        other2_x, other2_y = other2.execute()

        self.x = abs(other1_x + other2_x) // 2
        self.y = abs(other1_y + other2_y) // 2
        self.op = self.at
        return self.at()
        

def parse_instructions(data, start):
    seen = set()
    for instruction in data:
        instruction_parts = instruction.split(" ")

        source = instruction_parts[0]
        match instruction_parts[2]:
            case "at":
                op = Operation.at
                x, y = (int(k) for k in instruction_parts[-1].split(","))
                ref1 = None
                ref2 = None
            case "between":
                op = Operation.between
                x, y = None, None
                ref1 = instruction_parts[-3]
                ref2 = instruction_parts[-1]
            case _: #from
                op = Operation.distance_from
                x, y = (int(k) for k in instruction_parts[2].split(","))
                ref1 =  instruction_parts[-1]
                ref2 = None
        _ = Operation(source, op, x, y, ref1, ref2)
        if source not in seen:
            seen.add(source)
        else:
            print(source, end=", ")

    print(len(Operation.all_operations))
    return Operation.all_operations[start]


def solution_a():
    shovel : Operation = parse_instructions(data, "SHOVEL")

    shovel.execute()

    return str(shovel)

def solution_b():
    
    x_marks_the_spot : Operation = parse_instructions(data, "X")

    x_marks_the_spot.execute()

    return str(x_marks_the_spot)

print(solution_b())
#puzzle.answer_a = solution_a()
#puzzle.answer_b = solution_b()


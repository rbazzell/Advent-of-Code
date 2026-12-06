import sys
sys.path.insert(0, '')
from misc import aoc_utilities as aocu

puzzle = aocu.get_puzzle(__file__)
examples = puzzle.examples #returns list of Example objects
input_data = puzzle.input_data #returns string of input data

data = examples[0].input_data
data = input_data

data = [x[1:-1] for x in data.split(" ")]


from itertools import product

class Opcode:
    def __init__(self, inst=None, x=None, y=None, button=None):
        self.inst = inst.__get__(self, type(self))
        self.x = int(x) if x is not None else None
        self.y = int(y) if y is not None else None
        self.button = button

    def noop(self, obj:int):
        return obj

    def append(self, obj: int):
        if obj == 0:
            return self.x
        return obj * 10 + self.x

    def multiply(self, obj: int):
        return obj * self.x

    def divide(self, obj: int):
        return obj // self.x

    def replace(self, obj: int):
        return int(str(obj).replace(str(self.x), str(self.y)))
    
    def convert(self, obj: int):
        return int(oct(obj)[2:])

    def backspace(self, obj: int):
        if obj < 10:
            return 0
        return int(str(obj)[:-1])

    def __eq__(self, other):
        if not isinstance(other, Opcode):
            return False
        return (self.inst, self.x, self.y) == (other.inst, other.x,  other.y)

    def __hash__(self):
        return hash((self.inst, self.x, self.y))

    def __str__(self):
        return self.button
    
def find_opcodes(instructions):
    opcodes = set()

    for instruction in instructions:
        opcode = Opcode(Opcode.noop)
        match instruction[0]:
            case '*':
                # multiplication 
                opcode = Opcode(Opcode.multiply, instruction[1], button=instruction)
            case '/':
                # division
                opcode = Opcode(Opcode.divide, instruction[1], button=instruction)
            case 'o':
                # octal conversion
                opcode = Opcode(Opcode.convert, button=instruction)
            case 'b':
                # backspace
                opcode = Opcode(Opcode.backspace, button=instruction)
            case _:
                match len(instruction):
                    case 1:
                        # appending
                        opcode = Opcode(Opcode.append, instruction[0], button=instruction)
                    case 4:
                        # replacement
                        opcode = Opcode(Opcode.replace, instruction[0], instruction[3], button=instruction)
        opcodes.add(opcode)
    return opcodes

opcodes = find_opcodes(data)

def solution_a():
    times = set()
    for opcode1, opcode2, opcode3 in product(opcodes, repeat=3):
        time = 0

        time = opcode1.inst(time)
        time = opcode2.inst(time)
        time = opcode3.inst(time)

        times.add(time)

    return sum(times)

def solution_b():
    times = set()

    times_to_modify = {0}

    while times_to_modify:
        time = times_to_modify.pop()
        times.add(time)

        for opcode in opcodes:
            new_time = opcode.inst(time)
            if new_time not in times and new_time < 10_000:
                times_to_modify.add(new_time)

    return sum(times)

print(solution_b())
#puzzle.answer_a = solution_a()
puzzle.answer_b = solution_b()


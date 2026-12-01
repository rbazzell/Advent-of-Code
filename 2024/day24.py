import sys
sys.path.insert(0, '')
from misc import aoc_utilities as aocu
from heapq import heapify, heappop, heappush

puzzle = aocu.get_puzzle(__file__)
examples = puzzle.examples #returns list of Example objects
input_data = puzzle.input_data #returns string of input data

data = """x00: 0
x01: 1
x02: 0
x03: 1
x04: 0
x05: 1
y00: 0
y01: 0
y02: 1
y03: 1
y04: 0
y05: 1

x00 AND y00 -> z05
x01 AND y01 -> z02
x02 AND y02 -> z01
x03 AND y03 -> z03
x04 AND y04 -> z04
x05 AND y05 -> z00"""
data = input_data

class gate:
    def __init__(self, input1, type, input2, junk, output):
        self.in1 = input1
        self.in2 = input2
        self.type = type
        self.out = output

    def eval(self):
        if self.in1 in wires and self.in2 in wires:
            match self.type:
                case "AND":
                    wires[self.out] = wires[self.in1] & wires[self.in2]
                case "OR":
                    wires[self.out] = wires[self.in1] | wires[self.in2]
                case "XOR":
                    wires[self.out] = wires[self.in1] ^ wires[self.in2]

    def __lt__(self, other):
        self_count = (self.in1 in wires) + (self.in2 in wires)
        other_count = (other.in1 in wires) + (other.in2 in wires)
        return self_count >= other_count
        
    def __repr__(self):
        return f"{self.in1} {self.type} {self.in2} -> {self.out} : {self.evaled}"
    
wires, gates = data.split("\n\n")

wires = {line.split(": ")[0] : int(line.split(": ")[1]) for line in wires.split("\n")}

gates = [gate(*line.split()) for line in gates.split("\n")]
heapify(gates)

def solution_a():
    unevaluated_gates = gates
    while unevaluated_gates:
        gate = heappop(unevaluated_gates)
        gate.eval()
        heapify(unevaluated_gates)
    z_wires = sorted((wire for wire in wires.keys() if wire[0] == 'z'), reverse=True)

    output = 0
    for z_wire in z_wires:
        output = (output << 1) + wires[z_wire]
    return output
    
            

def solution_b():
    x_wires = sorted((wire for wire in wires.keys() if wire[0] == 'x'), reverse=True)
    y_wires = sorted((wire for wire in wires.keys() if wire[0] == 'y'), reverse=True)
    x, y = 0, 0
    for x_wire in x_wires:
        x = (x << 1) + wires[x_wire]
    for y_wire in y_wires:
        y = (y << 1) + wires[y_wire]
    s = x + y
    z = solution_a()

    bits_to_fix = list()
    for bit in range(len(x_wires)):
        if s % 2 != z % 2:
            bits_to_fix.append(bit)
        s >>= 1
        z >>= 1
    print(bits_to_fix)




print(solution_b())
#puzzle.answer_a = solution_a()
#puzzle.answer_b = solution_b()


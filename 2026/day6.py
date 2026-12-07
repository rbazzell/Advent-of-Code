import sys
sys.path.insert(0, '')
from misc import aoc_utilities as aocu

puzzle = aocu.get_puzzle(__file__)
examples = puzzle.examples #returns list of Example objects
input_data = puzzle.input_data #returns string of input data

data = examples[0].input_data
data = input_data

data = data.split("\n")


class Coordinate:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def __add__(self, other):
        if isinstance(other, Coordinate):
            return Coordinate(self.x + other.x, self.y + other.y)
        raise NotImplemented

    def __sub__(self, other):
        if isinstance(other, Coordinate):
            return Coordinate(self.x - other.x, self.y - other.y)
        raise NotImplemented

    def __rmul__(self, other):
        if isinstance(other, int):
            return Coordinate(self.x * other, self.y * other)
        raise NotImplemented

    def __str__(self):
        return f"{self.x},{self.y}"

    def __repr__(self):
        return str(self)

    def __eq__(self, obj):
        if not isinstance(obj, Coordinate):
            return False
        return self.x == obj.x and self.y == obj.y

    def __hash__(self):
        return hash((self.x, self.y))

    def inc_x(coordinate: Coordinate):
        return Coordinate(coordinate.x + 1, coordinate.y)
    
    def dec_x(coordinate: Coordinate):
        return Coordinate(coordinate.x - 1, coordinate.y)

    def inc_y(coordinate: Coordinate):
        return Coordinate(coordinate.x, coordinate.y + 1)

    def dec_y(coordinate: Coordinate):
        return Coordinate(coordinate.x, coordinate.y - 1)


def format_connections(data):
    connections = dict()

    for line in data:
        source_tile = int(line.split("-")[0])
        sink_tiles = {int(x) for x in line.split("-")[1].split(",")}

        if connections.get(source_tile) is None:
            connections[source_tile] = set()

        for sink_tile in sink_tiles:
            if connections.get(sink_tile) is None:
                connections[sink_tile] = set()

            connections[source_tile].add(sink_tile)
            connections[sink_tile].add(source_tile)

    return connections

def diagonal_move(connections, current_tile, previous_tile=None):
    if previous_tile is not None:
        orthogonal_possibilities = connections[current_tile] - connections[previous_tile]
    else:
        orthogonal_possibilities = set(connections[current_tile])

    diagonal_tile = (connections[orthogonal_possibilities.pop()] & \
                     connections[orthogonal_possibilities.pop()]) - {current_tile}

    return diagonal_tile.pop()

def find_orientation(connections: dict, anchors: dict):
    possible_orientations = [(Coordinate.inc_x, Coordinate.dec_x, Coordinate.inc_y, Coordinate.dec_y),
                             (Coordinate.inc_x, Coordinate.dec_x, Coordinate.dec_y, Coordinate.inc_y),
                             (Coordinate.dec_x, Coordinate.inc_x, Coordinate.inc_y, Coordinate.dec_y),
                             (Coordinate.dec_x, Coordinate.inc_x, Coordinate.dec_y, Coordinate.inc_y),
                             (Coordinate.inc_y, Coordinate.dec_y, Coordinate.inc_x, Coordinate.dec_x),
                             (Coordinate.inc_y, Coordinate.dec_y, Coordinate.dec_x, Coordinate.inc_x),
                             (Coordinate.dec_y, Coordinate.inc_y, Coordinate.inc_x, Coordinate.dec_x),
                             (Coordinate.dec_y, Coordinate.inc_y, Coordinate.dec_x, Coordinate.inc_x)]

    for orientation in  possible_orientations:
        grid = build_grid(connections, anchors, orientation)

        if grid is not None:
            return grid

    return grid
    


def is_collinear(connections,  a, b):
    collinear = (len(connections[a] & connections[b]) == 1)
    return collinear


def build_grid(connections: dict, anchors: dict, ops):
    plus_x, minus_x, plus_y, minus_y = ops
    grid = {1: anchors[1]}
    neighbors = sorted(connections[1])
    
    queue = [1] + neighbors

    # define x axis
    grid[neighbors[0]] = plus_x(anchors[1])

    # define y axis, if second neighbor is not collinear
    if is_collinear(connections, neighbors[1], neighbors[0]):
        grid[neighbors[1]] = minus_x(anchors[1])
    else:
        grid[neighbors[1]] = plus_y(anchors[1])

    # define y axis, if second neighbor is collinear
    if is_collinear(connections, neighbors[2], neighbors[0]):
        grid[neighbors[2]] = minus_x(anchors[1])
    elif is_collinear(connections, neighbors[2], neighbors[1]):
        grid[neighbors[2]] = minus_y(anchors[1])
    else:
        grid[neighbors[2]] = plus_y(anchors[1])

    # propogate
    while queue:
        tile = queue.pop(0)

        if tile in anchors and grid[tile] != anchors[tile]:
            return None

        unvisitied_neighbors = connections[tile] - set(grid.keys())
        visited_neighbors    = connections[tile] & set(grid.keys())

        for neighbor in unvisitied_neighbors:
            # Add neighbor to queue
            queue.append(neighbor)

            # Case 1: Neighbor shares a common neighbor with any visited neighbor
            for visited_neighbor in visited_neighbors:
                common_neighbors = (connections[neighbor] & connections[visited_neighbor] & set(grid.keys())) - {tile}
                if common_neighbors:
                    common_neighbor = next(iter(common_neighbors))
                    grid[neighbor] = grid[tile] + grid[common_neighbor] - grid[visited_neighbor]
                    break
            if grid.get(neighbor) is not None:
                # move on if coords are found
                continue
            
            # Case 2: Neighbor is collinear with any visited neighbor
            for visited_neighbor in visited_neighbors:
                if is_collinear(connections, neighbor, visited_neighbor):
                    grid[neighbor] = 2*grid[tile] - grid[visited_neighbor]
                    break
            
    return grid


def solution_a():
    connections = format_connections(data)

    four_corners = {tile for tile, neighbors in connections.items() if len(neighbors) == 2}

    tiles = {corner : None for corner in four_corners }

    while len(tiles) > 1:
        new_tiles = dict()
        for current_tile, previous_tile in tiles.items():
            new_tile = diagonal_move(connections, current_tile, previous_tile)

            new_tiles[new_tile] = current_tile
        tiles = new_tiles

    return tiles.popitem()[0]
            


def solution_b():
    connections = format_connections(data)

    # anchor_points = {1 : Coordinate(11, 20),
    #                  2 : Coordinate(10, 22),
    #                  3 : Coordinate(12, 20)}

    anchor_points = {1 : Coordinate(47, 30),
                     2 : Coordinate(29, 59),
                     3 : Coordinate(56, 35)}

    grid = find_orientation(connections, anchor_points)

    return str(grid[2026])

print(solution_b())
#puzzle.answer_a = solution_a()
puzzle.answer_b = solution_b()


from typing import Iterable

from dataclasses import dataclass

import math
import os
from pathlib import Path

PATH = os.path.dirname(__file__)
DATA_FILE_NAME = "data.txt"
TEST_FILE_NAME = "test_file.txt"

def load():
    
    data_file_path = Path(PATH, DATA_FILE_NAME)
    print(f"{data_file_path=}")
    
    points: list[Point3D] = []
    with open(data_file_path, mode='r', encoding="UTF-8") as input_file:
        for line in input_file:
            line = line.strip()
            coordinates = [int(v) for v in line.split(',')]
            points.append(Point3D(*coordinates))
    
    return points

@dataclass 
class Point3D:
    x:int
    y:int
    z:int
    
    def __repr__(self):
        return f"({self.x},{self.y},{self.z})"
    
    def __lt__(self, other):
        if (self.x, self.y, self.z) != (other.x, other.y, other.z):
            return (self.x, self.y, self.z) < (other.x, other.y, other.z)
        return id(self) < id(other)
    
    def as_tuple(self):
        return (self.x, self.y, self.z)


class JunctionBox:
    location: Point3D
    connections: set[JunctionBox]
    circuit: Circuit | None
    
    def __init__(self, location: Point3D):
        self.location = location
        self.connections = set()
        self.circuit = None
        
    def __repr__(self):
        id_ = 0 if self.circuit is None else self.circuit._id
        cons = ", ".join( [ str(c.location) for c in self.connections])
        return f"*JB*({self.location}, {id_}, con[{len(self.connections)}])"
    
    def add_connection(self, box: JunctionBox):
        if self == box:
            raise ValueError("Can't connect junction boxes to itself")
        if box in self.connections:
            raise ValueError(f"boxes {box} already connected to this junction boxes.")
        self.connections.add(box)
        
    def is_connected_to(self, other: JunctionBox) -> bool:
        """Return True if this junction box is already connected to other, otherwise return False"""
        return other in self.connections
    
    def as_tuple(self):
        return self.location.as_tuple()


class JunctionBoxDistance:
    distance: float
    box1: JunctionBox
    box2: JunctionBox
    
    def __init__(self, distance:float, box1: JunctionBox, box2: JunctionBox):
        self.distance = distance
        self.box1 = box1
        self.box2 = box2
    
    def __repr__(self):
        p1_str = f"({self.box1.location.x},{self.box1.location.y},{self.box1.location.z})"
        p2_str = f"({self.box2.location.x},{self.box2.location.y},{self.box2.location.z})"
        return f"(d={self.distance:.1f}, {p1_str}, {p2_str})"
    

class Connection:
    box1: JunctionBox
    box2: JunctionBox
    distance: float
    
    def __init__(self, box1: JunctionBox, box2: JunctionBox, distance:float):
        self.box1 = box1
        self.box2 = box2
        self.distance = distance
    
    def __repr__(self):
        return f"con(d:{self.distance:.1f} {self.box1}, {self.box2})"
    
    def connection_repr(self):
        box1, box2 = (self.box1, self.box2) if self.box1.location < self.box2.location else (self.box2, self.box1)
        return f"{box1.location}-{box2.location}"
      
      
class Circuit:
    boxes: set[JunctionBox]
    connections: set[Connection]
    _id: int
    
    _id_cls: int = 0
    @classmethod
    def next_id(cls) -> int:
        Circuit._id_cls +=1
        return Circuit._id_cls
    
    def __init__(self):
        self.boxes = set()
        self.connections = set()
        self._id = Circuit.next_id()
        
    def __repr__(self):
        str_1 = ", ".join([str(b) for b in self.boxes])
        
        return f"circuit_{self._id}[{len(self.boxes)}]({str_1} con:{self.connections_str()})"    
        
    def connections_str(self):
        con_list: list[ tuple[tuple[int,int,int], tuple[int,int,int]]] = []
        for c in self.connections:
            con_list.append( (c.box1.as_tuple(), c.box2.as_tuple()) )
        
        con_list.sort()
        con_strs = []
        for item in con_list:
            i0 = item[0]
            i1 = item[1]
            con_strs.append(f"({i0[0]},{i0[1]},{i0[2]})-({i1[0]},{i1[1]},{i1[2]})")
        return ", ".join(con_strs)
            
                
    def add_connection(self, connection: Connection, force=False):
        if not force:
            if connection.box1 in self.boxes and connection.box2 in self.boxes:
                raise ValueError(f"{connection.box1}, {connection.box2} already in circuit {self._id}")
            if connection.box1.circuit and connection.box1.circuit != self:
                raise ValueError(f"Junction box {connection.box1} already belongs to circuit {connection.box1.circuit}")
            if connection.box2.circuit and connection.box2.circuit != self:
                raise ValueError(f"Junction box {connection.box2} already belongs to circuit {connection.box2.circuit}")        
        
        self.boxes.add(connection.box1)
        self.boxes.add(connection.box2)
        self.boxes.update(connection.box1.connections)
        self.boxes.update(connection.box2.connections)
        self.connections.add(connection)
        box1 = connection.box1
        box2 = connection.box2
        box1.circuit = self
        box2.circuit = self
        box1.add_connection(box2)
        box2.add_connection(box1)
    
    def merge(self, other: Circuit):
        """Merge the other circuit into this circuit"""
        # copy boxes and connections from other into self
        # update all JunctionBoxes in self.boxes with the circuit from self
        self.boxes.update(other.boxes)
        self.connections.update(other.connections)
        for box in self.boxes:
            box.circuit = self
        
        other.boxes.clear()
        other.connections.clear()


def find_distance(point1: Point3D, point2: Point3D)  -> float:
    return  math.sqrt( (point2.x - point1.x)**2 + ( point2.y - point1.y) **2 + ( point2.z - point1.z ) **2 )

def compute_all_distances(boxes:list[JunctionBox]) -> list[JunctionBoxDistance]:
    distances: list[JunctionBoxDistance] = []
    for p1_index in range(0, len(boxes)):
        for p2_index in range(p1_index+1, len(boxes)):
            d = find_distance(boxes[p2_index].location, boxes[p1_index].location)
            distances.append(JunctionBoxDistance(d, boxes[p1_index], boxes[p2_index]))
    distances.sort(key= lambda pd: pd.distance, reverse=True)
    
    # sanity check that distance values always increase 
    last_distance: float = math.inf
    for i, d in enumerate(distances):
        # print(i,d)
        assert d.distance <= last_distance, f"improper sort: distances[{i}]:{d.distance:.1f} > {last_distance}"
        last_distance = d.distance
            
    
    
    return distances           

path_skips = 0
def next_shortest_path(distances:list[JunctionBoxDistance]):
    """Iterate the list in reverse order. The list is sorted in reverse"""
    global path_skips
    while distances:
        d = distances[-1]
        if not d.box1.is_connected_to(d.box2):
            c = Connection(d.box1, d.box2, d.distance)
            del distances[-1]
            return c
        else:
            path_skips += 1
    return None

def create_junction_boxes(points: list[Point3D]) -> list[JunctionBox]:
    # we might want to sort the boxes by x,y,z for some optimized purpose?
    boxes: list[JunctionBox] = []
    #sorted_points = sorted(points, key=lambda p: (p.x,p.y,p.z, id(p)))
    for p in points:
        boxes.append(JunctionBox(p))
    return boxes

def print_iterable(iter_: Iterable, message:str, reverse = False, limit=0):
    print(message)
    items = list(iter_)
    if reverse:
        items = reversed(items)
    for i, obj in enumerate(items):
        print(obj)
        if limit and i >= limit:
            print("...")
            break


def create_box_lookup(boxes):
    """Create and return a dict that maps the 3D coordinate as a tuple to a JunctionBox instance at that location"""
    box_lookup: dict[tuple[int,int,int], JunctionBox] = {}
    for box in boxes:
        box_lookup[box.as_tuple()] = box
    return box_lookup


def part1() -> None:
    points = load()
    #print(points)
    boxes: list[JunctionBox] = create_junction_boxes(points)
    box_lookup: dict[tuple[int,int,int], JunctionBox] = create_box_lookup(boxes)
    #print_iterable(boxes, f"Junction Boxes, {len(boxes)}, sorted by location:")    
    
    distances: list[JunctionBoxDistance] = compute_all_distances(boxes)
    # print(f"distances[{len(distances)}]: {list(reversed(distances))}\n")
    
    circuits: list[Circuit] = []
    unassigned_junction_boxes: set[JunctionBox] = set(boxes)
    for i in range(0, len(boxes)):
        # print_iterable(distances, f"distances[{len(distances)}]:", reverse=True, limit=5)
        connection: Connection = next_shortest_path(distances)
        # print("\n",connection)
        # here we need to determine if this connection should be added to an existing circuit, or a new one.
        # if both junction boxes have None for circuit, we add them to a new circuit, otherwise we add them to the circuit
        # specified by the property
        circuit: Circuit
        c1: Circuit = connection.box1.circuit
        c2: Circuit = connection.box2.circuit
        if c1 and c2 and c1 != c2:
            # here we have to merge the circuits
            c1.merge(c2)
            continue
        
        if c1 and c2:
            # print(f"skipping connection {connection}")
            continue  # both boxes are already in a circuit, skip this connection
        
        if c1 is None and c2 is None:
            circuit = Circuit()
            circuits.append(circuit)
        else:
            circuit = c1 if c1 else c2
        
        circuit.add_connection(connection)
        # print(circuit)
        unassigned_junction_boxes.discard(connection.box1)
        unassigned_junction_boxes.discard(connection.box2)

    print("............")
    # print(f"{circuits=}")
    print_iterable(circuits, "Circuits:")
    print(f"unassigned_junction_boxes[{len(unassigned_junction_boxes)}]: {unassigned_junction_boxes}")
    print()
    
    circuit_sizes: list[int] = sorted([ len(c.boxes) for c in circuits], reverse=True)
    print(f"{circuit_sizes=}")
    product = math.prod(circuit_sizes[:3])
    print(f"product of top three sizes = {product}")

def part2() -> None:
    points = load()
    #print(points)
    boxes: list[JunctionBox] = create_junction_boxes(points)
    box_lookup: dict[tuple[int,int,int], JunctionBox] = create_box_lookup(boxes)
    #print_iterable(boxes, f"Junction Boxes, {len(boxes)}, sorted by location:")    
    
    distances: list[JunctionBoxDistance] = compute_all_distances(boxes)
    # print(f"distances[{len(distances)}]: {list(reversed(distances))}\n")
    print(f"distances[{len(distances)}]")
    
    circuits: list[Circuit] = []
    unassigned_junction_boxes: set[JunctionBox] = set(boxes)
    connection: Connection | None = None
    skip_count = 0
    merge_count = 0
    for i in range(0, len(distances)):
        # print_iterable(distances, f"distances[{len(distances)}]:", reverse=True, limit=5)
        if len(unassigned_junction_boxes) == 0 and len(circuits) == 1:
            print(f"breaking i={i}")
            break
        connection = next_shortest_path(distances)
        # print("\n",connection)
        # here we need to determine if this connection should be added to an existing circuit, or a new one.
        # if both junction boxes have None for circuit, we add them to a new circuit, otherwise we add them to the circuit
        # specified by the property
        circuit: Circuit
        c1: Circuit = connection.box1.circuit
        c2: Circuit = connection.box2.circuit
        if c1 and c2 and c1 != c2:
            # here we have to merge the circuits
            c1.add_connection(connection, force=True)
            c1.merge(c2)
            
            circuits.remove(c2)
            merge_count += 1
            continue
        
        if c1 and c2:
            # print(f"skipping connection {connection}")
            skip_count +=1
            assert c1 == c2
            #continue  # both boxes are already in a circuit, skip this connection
        
        if c1 is None and c2 is None:
            circuit = Circuit()
            circuits.append(circuit)
        else:
            circuit = c1 if c1 else c2
        
        circuit.add_connection(connection, force=True)
        
        # print(circuit)
        # print(f"circuit_{circuit._id}[{len(circuit.boxes)}], unassigned:[{len(unassigned_junction_boxes)}]")
        # print("\n............")
        # print_iterable([ f"circuit_{c._id}[{len(c.boxes)}]" for c in circuits], "Circuits:")
        # print(f"unassigned:[{len(unassigned_junction_boxes)}]")
        # print("............")
        
        unassigned_junction_boxes.discard(connection.box1)
        unassigned_junction_boxes.discard(connection.box2)

    
    print("............")
    # print(f"{circuits=}")
    # print_iterable(circuits, "Circuits:")
    print("\n............")
    print_iterable([ f"circuit_{c._id}[{len(c.boxes)}]" for c in circuits], "Circuits:")
    print(f"unassigned:[{len(unassigned_junction_boxes)}]")
    print(f"{skip_count=}, {merge_count=}, {len(distances)=}, {path_skips=}")
    print("............")
    print()
    
    if len(unassigned_junction_boxes) == 0 and len(circuits) == 1:
        print(f"connection that first joins all junction boxes: {connection}")
        product = connection.box1.location.x * connection.box2.location.x
        print(f"{product=}")          
        
        # TOO  LOW: product=7853608
        # TOO HIGH: product=145895460    
        # CORRECT ANSWER product=42047840
    else:
        raise ValueError("Bad state. Finished processing all connections but did not merge them all as expected. ")

if __name__ == '__main__':
    part2()    

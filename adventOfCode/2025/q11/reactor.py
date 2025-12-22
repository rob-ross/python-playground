from functools import cache

import os
from pathlib import Path

PATH = os.path.dirname(__file__)
DATA_FILE_NAME = "data.txt"
TEST_FILE_NAME = "test_file.txt"

def load(file_name):
    """
    example line: [.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
    first section between [] shows how many total lights on the console and the # symbols indicate the desired final 
    state after applying the buttons. # means light is on
     the last section is wiring_str diagram, between curly braces {}
    middle section are the buttons "()"  and which lights they toggle on/off.
    
    """
    data_file_path = Path(PATH, file_name)
    print(f"{data_file_path=}")
    
    data = []
    with open(data_file_path, mode='r', encoding="UTF-8") as input_file:
        for line in input_file:
            line = line.strip()
            data.append(line)
    
    
    return data

class Node:
    name: str
    output_devices: set[Node]
    
    def __init__(self, name):
        self.name = name
        self.output_devices = set()
        
    def is_leaf(self):
        return len(self.output_devices) == 0
    
    def add_output(self, device: Node):
        self.output_devices.add(device)
        
    def __repr__(self) -> str:
        devices_str: str
        if self.output_devices:
            devices_str = ", ".join([ d.name for d in self.output_devices])
        else:
            devices_str = "out"
        return f"{self.name}: {devices_str}"

NODE_MAP: dict[str, Node] = {}

def build_graph(data: list[str]):
    global NODE_MAP
    NODE_MAP.clear()
    for line in data:
        name, _, outputs = line.partition(": ")
        node = NODE_MAP.get(name, Node(name))  # get existing node or create new one
        NODE_MAP[name] = node
        for device in outputs.split(" "):
            d = NODE_MAP.get(device, Node(device))
            NODE_MAP[device] = d
            node.add_output(d)
        
    
def count_paths(node: Node) -> int:
    """DFS recursively to find all output paths from the argument node"""
    if node.is_leaf():
        return 1
    
    num_paths = 0
    for child_node in node.output_devices:
        num_paths += count_paths(child_node)    
    return num_paths

@cache
def count_paths_that_visit_dac_and_ftt(node: Node, dac:bool, fft:bool)-> int:
    """DFS recursively to find all output paths from the argument node where path includes dcc and fft"""
    
    if node.is_leaf():
        if dac and fft:
            return 1
        else:
            return 0
    
    num_paths = 0
    if node.name == "dac":
        dac = True 
        #print("set dac to True")
    if node.name == "fft":
        fft = True
        #print("Set fft to True")
        
    for child_node in node.output_devices:
        paths= count_paths_that_visit_dac_and_ftt(child_node, dac, fft)
        num_paths += paths
    return num_paths

@cache
def count_paths_to_node(start_node:Node, end_node:Node) -> int:
    if start_node.name == end_node.name:
        return 1
        
    num_paths = 0
    for child_node in start_node.output_devices:
        num_paths += count_paths_to_node(child_node, end_node)
    return num_paths

def part1():
    data = load(TEST_FILE_NAME)
    #print(data)
    build_graph(data)
    num_paths = count_paths(NODE_MAP["you"])
    print(f"number of paths from 'you': {num_paths}")

def node_for_name(node_name:str) -> Node:
    return NODE_MAP[node_name]

def part2():
    #data = load("test_file2.txt")
    data = load(DATA_FILE_NAME)

    #print(data)
    build_graph(data)
    print(NODE_MAP)

    num_paths = count_paths_that_visit_dac_and_ftt(NODE_MAP["svr"], False, False)
    print(f"number of paths fromm 'svr': {num_paths}")
    
    # Trying to optimize:
    svr_to_fft_paths = count_paths_to_node(NODE_MAP["svr"], NODE_MAP["fft"])
    fft_to_dac_paths = count_paths_to_node(node_for_name("fft"), node_for_name("dac"))
    dac_to_out_paths = count_paths_to_node(node_for_name("dac"), node_for_name("out"))
                        
    print(f"number of paths fromm 'svr' to 'fft': {svr_to_fft_paths}")
    print(f"number of paths fromm 'fft' to 'dac': { fft_to_dac_paths }")
    print(f"number of paths fromm 'dac' to 'out': { dac_to_out_paths }")
    total_paths = svr_to_fft_paths * fft_to_dac_paths * dac_to_out_paths
    print(f"total paths: {total_paths}")
    assert num_paths == total_paths
    

    #print(f"number of paths fromm 'dac' to 'fft': { count_paths_to_node(node_for_name("dac"), node_for_name("fft")) }")
    
    
    
def main():
    part1()
    part2()


if __name__ == '__main__':
    main()
from collections import deque
from math import ceil
from itertools import permutations, product, combinations

TRACE: bool = False
total_iterations:int = 0

def verify(barcode:str, instr:str) -> bool:
    # can the instructions produce the barcode str?
    # first expand the instructions to be the size of the barcode
    expanded_instr: str = instr * ceil(len(barcode) / len(instr))
    # pair down expanded instruction to size of barcode
    expanded_instr = expanded_instr[:len(barcode)]
    
    # if TRACE:
    #     print(f"{barcode=}, {instr=}, {expanded_instr=}")
    
    #iterate over the barcode and expanded instruction
    # where the barcode element is not '?', it must match the element in the same
    # position in the instruction. If the element is '?' it matches any char in the instruction
    flag = True
    for i in range(len(barcode)):
        if barcode[i] != '?' and barcode[i] != expanded_instr[i]:
            flag = False
            break 
    if TRACE:    
        if flag:
            print(f"instructions {instr} verified to produce barcode {barcode}")
        else:
            ...
            # print(f"instructions {instr} fail to produce barcode {barcode}")
    return flag

def expand_instruction_str(barcode:str, instr:str) -> str:
    expanded_instr: str = instr * ceil(len(barcode) / len(instr))
    # pair down expanded instruction to size of barcode
    expanded_instr = expanded_instr[:len(barcode)]    
    return expanded_instr

def verify2(barcode:str, instr:str) -> bool:
    # can the instructions produce the barcode str?
    global total_iterations
    # if TRACE:
    #     print(f"{barcode=}, {instr=}, {expanded_instr=}")
    
    instr_len = len(instr)
    
    #iterate over the barcode and expanded instruction
    # where the barcode element is not '?', it must match the element in the same
    # position in the instruction. If the element is '?' it matches any char in the instruction
    flag = True
    i:int = 0
    while i < len(barcode):
        total_iterations += 1
        if barcode[i] == '?':
            i += 1
            continue  # wildcard in barcode matches anything
        instr_index = i % instr_len
        if instr[instr_index] == '?':
            # the instruction can be anything so capture the value we find in the 
            # barcode and scan again from the beginning 
            instr = instr[:instr_index] + barcode[i] + instr[instr_index + 1:]
            if TRACE:
                print(f"captured '{barcode[i]}' at barcode[{i}], instr[{instr_index}], new instructions: {instr}")
            # i = 0
            # continue
        if barcode[i] != instr[instr_index]:
            flag = False
            break
    
        i += 1    
            
            
    if TRACE:
        if flag:
            print(f"instructions {instr} verified to produce barcode {barcode}")
        else:
            ...
            # print(f"instructions {instr} fail to produce barcode {barcode}")
    return flag

def print_barcodes(bc:list[str], map_name:str):
    
    print(f"First 10 barcodes in {map_name}: {len(bc)}")
    for i,s in enumerate(bc):
        print(s)
        if (i> 10 ):
            break

def load( file_name:str ) -> list[str] :
    result: list[str] = []
    with (open(file_name, "r") as infile):
        for s in infile:
            s = s.rstrip('\n')
            result.append(s)
    print_barcodes( result, file_name)
    return result




def longest_barcode(bc: list[str]):
    longest:int = 0
    longbc:str = ""
    for s in bc:
        if len(s) > longest:
            longest = len(s)
            longbc = s
    
    print(f"longest barcode is {longbc}, len={longest}")


    
    
def find_shortest_instruction(barcode:str) -> int:
    ...
    # we need the unique letters from the barcode
    letters:set[str] = {*barcode}
    if '?' in letters:
        letters.remove('?')
        
    if TRACE:
        print(f"unique letters in '{barcode}': {letters}")
    
    if len(letters) == 0:
        return 1 # all wildcards, any one letter instruction works.
    
    # try one letter solutions. scan string and find first non-'?'
    # for l in letters:
    #     if verify(barcode, l):
    #         # print(f"instruction '{l}' solves {barcode}")
    #         return 1
    # 
    # # try two letter solutions
    # for inst in permutations(barcode, 2):
    #     if verify(barcode, "".join(inst)):
    #         print(f"instruction '{ "".join(inst)}' solves {barcode}")
    #         return 2
    
    
    iteration_count:int = 0
    shortest_len:int = 0
    for length in range(1,len(barcode) + 1):
        inst_list:list[str] = [*letters]
        if len(inst_list) < length:
            inst_list.extend([ *('?' * (length - len(inst_list)) ) ])
        if TRACE:            
            print(f"\n*** Length={length} ***")
            print(f"permute list: {inst_list}")
        # for inst in product( letters, repeat=length):
        # for inst in permutations( inst_list, length):
        for inst in product( inst_list, repeat=length):            
            iteration_count += 1
            if verify2(barcode, "".join(inst)):
                if TRACE:
                    print(f"instruction '{ "".join(inst)}' solves {barcode} with {length}")
                shortest_len = length
                break
        if shortest_len > 0 :
            break
            
    global total_iterations
    total_iterations += iteration_count    
    return shortest_len


def find_shortest_instruction2(barcode:str) -> int:
    ...
    # modify the original. We'll try to match substrings of the string
    # instead of permuting unique letters
    global total_iterations

    iteration_count:int = 0
    shortest_len:int = 0
    found_solution: bool = False
    for i in range(0, len(barcode)):
        shortest_len += 1
    
        for j in range(0, len(barcode) - i):
            ...
            deq = deque(barcode[j:j+i + 1 ])
            # try all rotations of the instructions
            for k in range(0, len(deq)):
                iteration_count += 1    
                inst_str:str = "".join(deq)
                if verify(barcode,inst_str ):
                    if TRACE:
                        print(f"instruction '{inst_str }' solves {barcode}")
                    found_solution = True
                    break
                deq.rotate(1)
            if found_solution:
                break
        if found_solution:
            break
                
            
    total_iterations += iteration_count
    return shortest_len


def verify_run_length(barcode:str, letters:set, min_run_size:int):
    ...
    # print(f"cominations for {letters} choose {2}, run size {min_run_size}:")
    for (a, b) in permutations(letters, 2):
        # print(f"({a},{b}), ")
        ...
        start: int = 0
        i:int = 0
        j:int = 0
        try:
            while start < len(barcode):
                i = barcode.find(a, start)
                j = barcode.find(b, i)
                if i == -1 or j == -1 :
                    break
                    
                # if TRACE:
                #     print(f"distance between ({a}[{i}],{b}[{j}]) is { j - i}")
                    
                if (j-i) < min_run_size:
                    return False
                start = i + 1    
        except ValueError:
            # no more a's to find
            pass
            
    return True            



def find_shortest_instruction3(barcode:str) -> int:
    global total_iterations
    letters:set[str] = {*barcode}
    if '?' in letters:
        letters.remove('?')

    if TRACE:
        print(f"unique letters in '{barcode}': {letters}")
    
    
    if len(letters) < 2:
        return 1
    
    

    found_solution: bool = False
    num_instructions:int = 0
    
    iter_report_steps = 1_000_000
    iter_next_report_step = iter_report_steps
    
    for num_instructions in range(len(letters), len(barcode) + 1):
        # if TRACE:
        #     print(f"\n*** Length={num_instructions} ***")
        print(f"\n*** Length={num_instructions} ***")
                
        
        # if not verify_run_length(barcode, letters, num_instructions):
        #     continue  # not enough space between letters for this number of instructions?
            
        for j in range(0, len(barcode) - num_instructions + 1):
            ...
            # deq = deque(barcode[j:j+num_instructions  ])
            # try all rotations of the instructions
            # for k in range(0, len(deq)):
            total_iterations += 1
            if total_iterations > iter_next_report_step:
                print(f"total_iterations: {total_iterations}")
                iter_next_report_step += iter_report_steps
            
            # inst_str:str = "".join(deq)
            inst_str:str = barcode[j:j+num_instructions  ]
            if verify2(barcode,inst_str ):
                if TRACE:
                    print(f"instruction '{inst_str }' solves {barcode}")   
                print(f"instruction '{inst_str }' solves {barcode}")
            
                found_solution = True
                break
            # deq.rotate(1)
            if found_solution:
                break
        if found_solution:
            break
    
    return num_instructions if found_solution else 0
    



def prob1(file_name:str):
    print(f"DAY 4 PROBLEM 1")
    
    global total_iterations
    total_iterations = 0
    
    codes = load(file_name)
    successes:int = 0
    failures:int = 0
    total_instructions: int = 0 
    for barcode in codes:
        shortest:int = find_shortest_instruction(barcode)
        total_instructions += shortest
        if shortest != 0:
            successes +=1
        else:
            failures += 1
            print(f"no solution: {barcode}")
    
    print(f"{total_instructions=}")
    print(f"{successes=}, {failures=}")
    print(f"{total_iterations=}")

def prob2(file_name:str):
    print(f"DAY 4 PROBLEM 2")
    
    global total_iterations
    total_iterations = 0
    codes = load(file_name)
    successes:int = 0
    failures:int = 0
    total_instructions: int = 0
    for barcode in codes:
        shortest:int = find_shortest_instruction3(barcode)
        total_instructions += shortest
        if shortest != 0:
            successes +=1
        else:
            failures += 1
            print(f"no solution: {barcode}")
    
    print(f"{total_instructions=}")
    print(f"{successes=}, {failures=}")
    print(f"{total_iterations=}")


def main():
    ...
    # find_shortest_instruction("o??v???y")
    # instruction 'o?yv?' solves o??v???y
    # longest_barcode(load("barcodes.txt"))
    
    # global TRACE
    # TRACE = True
    # find_shortest_instruction("bbr???")
    # print(f"{total_iterations=}")
    
    # prob1("q1/test1.txt")
    # prob2("q1/test1.txt")

    # prob1("barcodes.txt")
    # prob1("q2/test1.txt")
    

    
    """
    total_instructions=16
    successes=6, failures=0
    total_iterations=1623
    """

    # prob2("q1/test1.txt")
    # prob2("q2/barcodes.txt")
    # find_shortest_instruction2("o??v???y") # o??v?
    # find_shortest_instruction3("ro")
    
    
    # prob1("barcodes.txt")
    # prob2("barcodes.txt")

    # verify_run_length("o??v???y", {"o","v","y"}, 4)
    
    # verify2("o??v???y" ,"o??v?")
    
    # prob2("q1/test1.txt")
    prob2("q2/barcodes.txt")


if __name__ == '__main__':
    main()    
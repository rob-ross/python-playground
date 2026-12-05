import time

TRACE: bool = False
total_iterations:int = 0

def load( file_name:str ) -> list[str] :
    result: list[str] = []
    with (open(file_name, "r") as infile):
        for s in infile:
            s = s.rstrip('\n')
            result.append(s)
    return result

def barcode_str(barcode:str):
    display_len = len(barcode) if len(barcode) < 100 else 100
    result:str = barcode[:display_len]
    if display_len < len(barcode):
        result += "..."
    return result


def verify2(barcode:str, instr:str) -> bool:
    # can the instructions produce the barcode str?
    global total_iterations
    instr_len = len(instr)
    
    #iterate over the barcode and expanded instruction
    # where the barcode element is not '?', it must match the element in the same
    # position in the instruction. If the element is '?' it matches any char in the instruction
    # if the instruction is '?' and the barcode element is not, capture that element as the 
    # instruction for that position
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
            instr = instr[:instr_index] + barcode[i] + instr[instr_index + 1:]
        
            # if TRACE:
            #     print(f"captured '{barcode[i]}' at barcode[{i}], instr[{instr_index}], new instructions: {instr}")
        
        if barcode[i] != instr[instr_index]:
            flag = False
            break
        
        i += 1
     
    if TRACE and flag:
        print(f"instruction '{instr}' \n      solves {barcode_str(barcode)}")

    return flag


def find_shortest_instruction3(barcode:str) -> int:
    global total_iterations
    letters:set[str] = {*barcode}
    if '?' in letters:
        letters.remove('?')
    if len(letters) < 2:
        return 1
    found_solution: bool = False
    num_instructions:int = 0
    iter_report_steps = 10_000_000
    iter_next_report_step = iter_report_steps
    
    for num_instructions in range(len(letters), len(barcode) + 1):
        if TRACE:
            if not num_instructions % 100:                
                print(f"*** Length={num_instructions} ***")
        for i in range(0, len(barcode) - num_instructions + 1):
            total_iterations += 1
            if total_iterations > iter_next_report_step:
                if TRACE:
                    print(f"total_iterations: {total_iterations}")
                iter_next_report_step += iter_report_steps
            
            inst_str:str = barcode[i:i+num_instructions  ]
            if verify2(barcode,inst_str ):
                # if TRACE:
                #     print(f"instruction '{inst_str }' \n      solves {barcode_str(barcode)}")
                
                found_solution = True
                break
            if found_solution:
                break
        if found_solution:
            break
    return num_instructions if found_solution else 0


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
            print(f"no solution for: {barcode_str(barcode)}")
    
    print(f"{total_instructions=}")
    print(f"{successes=}, {failures=}")
    print(f"{total_iterations=}")


def main():
    global TRACE
    # TRACE = True
    start = time.perf_counter()
    prob2("barcodes.txt")
    print(f"Elapsed: {time.perf_counter() - start:.3f} seconds")
    """
    DAY 4 PROBLEM 2
    total_instructions=1965
    successes=1, failures=0
    total_iterations=309449084
    Elapsed: 91.012 seconds
    """

if __name__ == '__main__':
    main()    
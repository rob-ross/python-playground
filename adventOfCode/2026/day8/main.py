
class Params:
    seed:str
    start:int
    length:int
    
    def __init__(self, seed, start, length) -> None:
        super().__init__()
        self.seed = seed
        self.start = start
        self.length = length
        
    def __repr__(self)->str:
        return f"Params(seed={self.seed}, start={self.start}, length={self.length}"

def load( file_name:str ) -> Params :
    result: list[str] = []
    with (open(file_name, "r") as infile):
        for s in infile:
            s = s.rstrip('\n')
            result.append(s)
    
    print(f"location instructions: {result}")
    seed = result[0][6:]
    start = int(result[1][16:])
    length = int(result[2][17:])
    params = Params(seed, start, length)
    print(f"Params: {params}")
    return params

def part1(file_name: str):
    params: Params = load(file_name)
    expanded = params.seed
    step:int = 1
    while len(expanded) < (params.start + params.length):
        #copy step chars starting at step to the end of password in reverse order
        to_copy = expanded[step - 1: step - 1 + step][::-1]
        print(f"Step {step}:\n{expanded}\n")
        expanded = expanded + to_copy
        print(f"{expanded}\n")
        step += 1
    
    password = expanded[params.start-1:params.start - 1 + params.length]
    print(f"password: {password}")
    
def main():
    ...
    # part1("q1/test1.txt")
    part1("q1/password_params.txt")




if __name__ == '__main__':
    main()
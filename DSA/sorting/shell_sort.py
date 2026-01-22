
def t1(sequence: list[int]):
    print(sequence)
    
    for i, num in enumerate(sequence):
        print(f"{i=:2}. {num:5}: {num/52 = :>6}, {num/5 = :>6}, {num/3 = :>6}")
        

def t2():
    step = 52
    N: int = 100  # max element searched
    sequence = [ step ]  # initialize with first element.
    for i in range(2, N + 1):
        n_potential = i * step
        if (n_potential / 5 > sequence[ -1 ] / 3 ):
            sequence.append(n_potential)
            
    t1(sequence)
    
    
if __name__ == '__main__':
    t2()    
        
        
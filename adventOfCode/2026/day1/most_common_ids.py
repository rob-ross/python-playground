from collections import Counter


def load_ids( file_name:str ) -> Counter :
    c: Counter = Counter()
    with (open(file_name, "r") as infile):
        s:str
        for s in infile:
            s = s.rstrip('\n')
            id_:int = int(s)
            c[s] += 1
    return c

def top_3_ids():
    c:Counter = load_ids("day1_ids.txt")
    print(f"c has {len(c)} elements.")
    top_3: list[tuple[str,int]] = c.most_common(3)
    print(f"Top 3 elements are: {top_3}")
    
    product:int = 1
    for i in range(3):
        id_:int = int(top_3[i][0].replace('\n','', 1))
        print(f"id: {id_}")
        product *= id_
    
    print(f"final product of top 3 ids is: {product}")    


def bottom_3_ids() :
    c:Counter = load_ids("day1_ids.txt")
    print(f"c has {len(c)} elements.")
    least_common_3: list[tuple[str,int]] = c.most_common()[:-3-1:-1]       # n least common elements
    #  equivalent to [:-4:-1]
    # This starts at the last item, moves backwards, and stops before index -4. 
    # It therefore takes items at indexes -1, -2, and -3: the three least common, in ascending count order.
    print(f"Least 3 elements are: {least_common_3}")
   
    
    product:int = 1
    for i in range(3):
        id_:int = int(least_common_3[i][0].replace('\n','', 1))
        print(f"id: {id_}")
        product *= id_

    print(f"final product of lead common 3 ids is: {product}")

def main():
    top_3_ids()
    print("")
    bottom_3_ids()
    
    
if __name__ == '__main__':
    main()
    
    
"""
Output:
c has 501 elements.
Top 3 elements are: [('383\n', 7), ('924\n', 6), ('740\n', 6)]
id: 383
id: 924
id: 740
final product of top 3 ids is: 261880080

"""    
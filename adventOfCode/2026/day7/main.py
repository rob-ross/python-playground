from enum import Enum


class Location:
    name:str
    x:int
    y:int
    
    def __init__(self, name:str, x:int, y:int) -> None:
        super().__init__()
        self.name = name
        self.x = x
        self.y = y
        
    def __repr__(self) -> str:
        return f"Location(name={self.name}, x={self.x}, y={self.y})"


class Halfway:
    name:str
    ref1:str
    ref2:str
    
    def __init__(self, name, ref1, ref2) -> None:
        super().__init__()
        self.name = name
        self.ref1 = ref1
        self.ref2 = ref2

    def __repr__(self) -> str:
        return f"Halfway(name={self.name}, ref1={self.ref1}, ref2={self.ref2})"


class From:
    name:str
    rel_x:int
    rel_y:int
    ref:str
    
    def __init__(self, name, rel_x, rel_y, ref_name) -> None:
        super().__init__()
        self.name = name
        self.rel_x = rel_x
        self.rel_y = rel_y
        self.ref = ref_name
    
    def __repr__(self) -> str:
        return f"From(name={self.name}, rel_x={self.rel_x}, rel_y={self.rel_y}, ref={self.ref})"        

class LocationVariations:
    loc:  dict[str, Location]
    frm:  dict[str, From]
    half: dict[str, Halfway]

    def __init__(self, loc: dict[str, Location], frm: dict[str, From], half: dict[str, Halfway]) -> None:
        self.loc = loc
        self.frm = frm
        self.half = half
    

def load( file_name:str ) -> list[str] :
    result: list[str] = []
    with (open(file_name, "r") as infile):
        for s in infile:
            s = s.rstrip('\n')
            result.append(s)
    
    # print(f"location instructions: {result}")
    return result



def expand_location(loc:str, maps:LocationVariations)->Location|None:
    ...
    if loc in maps.loc:
        return maps.loc[loc]
    
    if loc in maps.frm:
        f = maps.frm[loc]
        ref = expand_location(f.ref, maps)
        if ref == None:
            # reference doesn't exist, we can delete the From object
            maps.frm.pop(loc)
            return None
            
        maps.loc[loc] = Location(loc, ref.x + f.rel_x, ref.y + f.rel_y)
        maps.frm.pop(loc)
        return maps.loc[loc]
        
    elif loc in maps.half:
        h = maps.half[loc]
        ref1 = expand_location(h.ref1, maps)
        if ref1 == None:
            # this reference doesn't exist, remove the Halfway object
            maps.half.pop(loc)
            return None
        ref2 = expand_location(h.ref2, maps)
        if ref2 == None:
            maps.half.pop(loc)
            return None
        new_x = (ref1.x + ref2.x) // 2
        new_y = (ref1.y + ref2.y) // 2
        maps.loc[loc] = Location(loc, new_x, new_y)
        maps.half.pop(loc)
        return maps.loc[loc]
        
    return None


def make_locations(input:list[str]) -> dict[str, Location]:
    loc_map: dict[str, Location] = {}
    from_map: dict[str, From] = {}
    halfway_map: dict[str, Halfway] = {}
    
    for line in input:
        name = line.split(" is ")[0]
        data = line.split(" is ")[1]
        if data.startswith("at"):
            # exact location
            x,y = data[3:].split(",")
            loc:Location = Location(name, int(x), int(y))
            loc_map[name] = loc
        elif data.startswith("between"):
            # halfway relative location
            s1, s2 = data[8:].split(" and ")
            halfway_map[name] = Halfway(name, s1, s2)
        else:
            # offset from a location
            x,y = data.split(" from ")[0].split(",")
            ref = data.split(" from ")[1]
            from_map[name] = From(name, int(x), int(y), ref)
        
    
    # print(f"from map:")
    # for k,v in from_map.items():
    #     print(f"from_map[{k}] = {v}")
    # 
    # print(f"halfway map:")
    # for k,v in halfway_map.items():
    #     print(f"halfway_map[{k}] = {v}")
        
    # # if a From entry references something not in any map, remove it
    # from_iter_set = set(from_map.items())
    # for k,v in from_iter_set:
    #     ...
    #     if v.ref == k:
    #         # self reference. 
    #         from_map.pop(k)
    #     if v.ref not in loc_map and v.ref not in halfway_map:
    #         from_map.pop(k)
    # 
    # 
    # half_iter_set = set(halfway_map.items())
    # for k, v in half_iter_set:
    #     ...
    #     if (v.ref1 not in loc_map and v.ref1 not in from_map and
    #             v.ref2 not in loc_map and v.ref2 not in loc_map):
    #         halfway_map.pop(k)       
    # 
    # print(f"loc map:")
    # for k,v in loc_map.items():
    #     print(f"loc_map[{k}] = {v}")
    #     
    # print(f"from map:")
    # for k,v in from_map.items():
    #         print(f"from_map[{k}] = {v}")
    # 
    # print(f"halfway map:")
    # for k,v in halfway_map.items():
    #     print(f"halfway_map[{k}] = {v}")      
        

        
    # resolve the incomplete From and Halfway locations
    maps = LocationVariations(loc_map, from_map, halfway_map)
    steps:int = 0
    while (len(from_map)>0 or len(halfway_map)>0):
        steps += 1
        from_iter_set = set(from_map.items())
        for k,v in from_iter_set:
            expand_location(k, maps )
            # if v.ref in loc_map:
            #     # we can resolve this location
            #     ref_loc = loc_map[v.ref]
            #     loc_map[k] = Location(k, ref_loc.x + v.rel_x, ref_loc.y + v.rel_y)
            #     from_map.pop(k)
        
        half_iter_set = set(halfway_map.items())
        for k, v in half_iter_set:
            expand_location(k, maps )
            # if v.ref1 in loc_map and v.ref2 in loc_map:
            #     ref1 = loc_map[v.ref1]
            #     ref2 = loc_map[v.ref2]
            #     new_x = (ref1.x + ref2.x) // 2
            #     new_y = (ref1.y + ref2.y) // 2
            #     loc_map[k] = Location(k, new_x, new_y)
            #     halfway_map.pop(k)
           
        if steps > 3:    
            print(f"from map (len:{len(from_map)}:")
            for k,v in from_map.items():
                    print(f"from_map[{k}] = {v}")
    
            print(f"halfway map (len:{len(halfway_map)}:")
            for k,v in halfway_map.items():
                print(f"halfway_map[{k}] = {v}")   
                
            break    
        
        
    print(f"\nloc map (len:{len(loc_map)}):")
    for k,v in loc_map.items():
        print(f"loc_map[{k}] = {v}")
    
    print(f"from map:")
    for k,v in from_map.items():
        print(f"from_map[{k}] = {v}")
    
    print(f"halfway map:")
    for k,v in halfway_map.items():
        print(f"halfway_map[{k}] = {v}")
    
    return loc_map         
        

def part1(file_name: str):
    make_locations(load(file_name))
    

def main():
    ...
    # part1("q1/test1.txt")
    part1("q1/location_instructions.txt")
    
    # part2("q1/test1.txt")    
    # part2("q1/instruction_manual.txt")



if __name__ == '__main__':
    main()
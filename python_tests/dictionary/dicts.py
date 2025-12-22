from typing import Mapping


class Logger:
    def error(self, *args, **kwargs) -> None:
        print(args, kwargs)
        
def solarpunk(payload:dict) -> None:
    logger = Logger()
    
    key = "panel_size"
    if payload.get(key, 0) is None:
        print(f"dictionary that logs error: {payload}")
        logger.error(
            "incomplete payload, API is not up-to-date",
            extra={"missing_key": key},
        )
        
def t_solarpunk() -> None:
    solarpunk({"panel_size": None})
    solarpunk({})
    solarpunk({"game":42})
    

def iHaveAsmallDict() -> None:
    d1 = {"a" : 1, "b" : 2, "c" : 5}
    d2 = {"a" : 3, "b" : 4, "d" : 6}
    
    dictt = d2 | d1

    for val in dictt.values():
        print(val, end="")  # a=1,b=2,d=6, c=5 1265
        
    
def main() -> None:
    # t_solarpunk()
    iHaveAsmallDict()
    
if __name__ == '__main__':
    main()
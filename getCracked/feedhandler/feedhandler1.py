# Write your solution here.
# Python version 3.12.3
## All the packages you need to complete this problem are already installed
## for you in our local (sandbox) virtual environment.
from dataclasses import dataclass
from enum import Enum, auto


type Quantity = int
type Price = float
type SeqNo = int


# DO NOT MODIFY
class Event(Enum):
    DISCONNECT = auto()
    ADD = auto()
    CHANGE = auto()
    DELETE = auto()

# DO NOT ADD OR DELETE ANY DATACLASS FIELDS
@dataclass(frozen=True, slots=True)
class DataBlock:
    event: Event
    price: Price | None
    quantity: Quantity | None
    seqNo: SeqNo
    isBuy: bool | None


@dataclass(frozen=True, slots=True)
class OrderBook:
    bids: dict[Price, Quantity]
    asks: dict[Price, Quantity]
    
    def to_string(self) -> str:
        return f"Bids: {self.bids}, Asks: {self.asks}"
    
    def add(self, data_block: DataBlock):
        dict_ = self.bids if data_block.isBuy else self.asks
        dict_[data_block.price] = data_block.quantity
        
    def delete(self, data_block: DataBlock):
        dict_ = self.bids if data_block.isBuy else self.asks
        if data_block.price in dict_:
            del dict_[data_block.price]
            
    def change(self, data_block: DataBlock):
        dict_ = self.bids if data_block.isBuy else self.asks
        dict_[data_block.price] = dict_[data_block.price] + data_block.quantity
        
    def process_event(self, data_block: DataBlock):
        if data_block.event == Event.ADD:
            self.add(data_block)
        elif data_block.event == Event.CHANGE:
            self.change(data_block)
        elif data_block.event == Event.DELETE:
            self.delete(data_block)


@dataclass(frozen=True, slots=True)
class Snapshot:
    book: OrderBook
    asOfSeqNo: SeqNo

EMPTY_ORDERBOOK: OrderBook = OrderBook({},{})

class EventStream:
    def __init__(self):
        self.orderBook: OrderBook = EMPTY_ORDERBOOK
        self.disconnected = False
        self.data_blocks: dict[int, DataBlock] = {}
        self.seq_no_wanted = 0
        self.first_snapshot = True
        
    # Implement this
    def processMessage(self, msg: DataBlock | Snapshot) -> None:
        if isinstance(msg, Snapshot):
            self.disconnected = False
            self.orderBook: OrderBook = msg.book
            self.seq_no_wanted = msg.asOfSeqNo + 1
            if self.first_snapshot:
                self.seq_no_wanted = msg.asOfSeqNo
            self.first_snapshot = False
            self.apply_data_blocks()
            
        else:
            if msg.event == Event.DISCONNECT:
                self.orderBook: OrderBook = EMPTY_ORDERBOOK
                self.disconnected = True
            elif self.disconnected:
                self.data_blocks[msg.seqNo] = msg
            else:
                self.data_blocks[msg.seqNo] = msg
                self.apply_data_blocks()

    def apply_data_blocks(self):
        seq_no_wanted = self.seq_no_wanted
        while seq_no_wanted in self.data_blocks:
            db = self.data_blocks[seq_no_wanted]
            del self.data_blocks[seq_no_wanted]
            seq_no_wanted += 1
            if db.event == Event.DISCONNECT:
                self.processMessage(db)
                break
            else:
                # self.orderBook.process_event(db)
                target_dict = self.orderBook.bids if db.isBuy else self.orderBook.asks
                match db.event:
                    case Event.ADD:
                        target_dict[db.price] = db.quantity
                    case Event.CHANGE:
                        target_dict[db.price] += db.quantity
                    case Event.DELETE:
                        # target_dict.pop(db.price, None)
                        del target_dict[db.price]
    
        self.seq_no_wanted = seq_no_wanted
    

def example1():
    e = EventStream()
    snapShot_1 = Snapshot(OrderBook({1:2}, {5:3}), 1)
    datablock_1 = DataBlock(Event.ADD, 2, 5, 1, True)
    datablock_2 = DataBlock(Event.DELETE, 5, None, 2, False)
    
    e.processMessage(snapShot_1) # As of SeqNo 1
    e.processMessage(datablock_1) # SeqNo 1
    e.processMessage(datablock_2) # SeqNo 2
    # Final OrderBook = Bids: {1:2, 2:5}, Asks: {}
    print(e.orderBook.bids, e.orderBook.asks)
    
def example2():
    e = EventStream()
    snapshot_1 = Snapshot(OrderBook({1:2}, {5:3}), 1)
    dataBlock_1 = DataBlock(Event.DISCONNECT, None, None, 1, None)
    dataBlock_2 = DataBlock(Event.CHANGE, 5, 5, 3, True)
    dataBlock_3 = DataBlock(Event.CHANGE, 7, -2, 2, False)
    snapShot_2 = Snapshot(OrderBook({5:2}, {7:3}), 2)
    
    e.processMessage(snapshot_1) # As of SeqNo 1
    e.processMessage(dataBlock_1) # SeqNo 1
    e.processMessage(dataBlock_2) # SeqNo 3
    e.processMessage(dataBlock_3) # SeqNo 2
    e.processMessage(snapShot_2) # As of SeqNo 2
    # Final OrderBook = Bids: {5:5}, Asks: {7:3}
    print(e.orderBook.bids, e.orderBook.asks)

def t_AddEvent() -> None:
    #In Order and Shown Testcase
    snapshot = Snapshot(OrderBook({5: 2, 6: 7}, {20: 5, 12: 1}), 1) #Snapshot As of SeqNo 1
    addDataBlock = DataBlock(Event.ADD, 10, 5, 1, False) #ADD Price: 10 Quantity: 1 SeqNo: 1 in Asks
    
    e = EventStream()

    e.processMessage(snapshot) #As of SeqNo 1
    e.processMessage(addDataBlock) #SeqNo 1
    # {5: 2, 6: 7} {20: 5, 12: 1, 10: 5}
    print(e.orderBook.bids, e.orderBook.asks)
    
def t_changeEvent() -> None:
    #In Order and Shown Testcase
    snapshot = Snapshot(OrderBook({5: 15, 6: 7}, {17: 5}), 1) #Snapshot As of SeqNo 1
    changeDataBlock = DataBlock(Event.CHANGE, 5, -7, 1, True) #CHANGE Price: 10 Quantity: 1 SeqNo: 1 in Bids
    e = EventStream()
    e.processMessage(snapshot) #As of SeqNo 1
    e.processMessage(changeDataBlock) #SeqNo 1
    print(e.orderBook.bids, e.orderBook.asks)
    
def t_type() :
    lst = [1,2,3,4,5,6,7,8,9,10]

    l = [n ** n for n in lst]
    s = {n ** n for n in lst}
    d = {n : n **n for n in lst}
    # The syntax ( ... for ... in ... ) creates a generator expression.
    gen_expr = (n ** n for n in lst)

    # To create a tuple, you must pass the generator to the tuple() constructor.
    # When a generator is the SOLE argument to a function, its parentheses are optional.
    t_with_parens = tuple((n ** n for n in lst))
    t_without_parens = tuple(n ** n for n in lst) # This is more idiomatic Python

    print(type(l))
    print(type(s))
    print(type(d))
    print(type(gen_expr))
    print(type(t_with_parens))
    print(f"Tuple created with parens is the same as without: {t_with_parens == t_without_parens}")
    
def comprehension_vs_generator():
    """
    Demonstrates that list comprehensions are not just syntactic sugar
    for list(generator_expression). They compile to different, more
    optimized bytecode.
    """
    import dis

    print("\n--- Bytecode for List Comprehension: [x*x for x in range(5)] ---")
    # This uses a special LIST_APPEND opcode inside a loop, building the list directly.
    dis.dis('[x*x for x in range(5)]')

    print("\n--- Bytecode for List from Generator: list(x*x for x in range(5)) ---")
    # This first builds a generator object and then calls list() on it,
    # which is a two-step process.
    dis.dis('list(x*x for x in range(5))')


if __name__ == '__main__':
    # example1()
    # example2()
    #t_AddEvent()
    t_changeEvent()
    # t_type()
    # comprehension_vs_generator()
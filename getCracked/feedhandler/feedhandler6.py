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
        del dict_[data_block.price]
    
    def change(self, data_block: DataBlock):
        dict_ = self.bids if data_block.isBuy else self.asks
        dict_[data_block.price] = dict_[data_block.price] + data_block.quantity
    
    def process_event(self, data_block: DataBlock):
        match data_block.event:
            case Event.ADD:
                self.add(data_block)
            case Event.CHANGE:
                self.change(data_block)
            case Event.DELETE:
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
        self.data_blocks: dict[SeqNo, DataBlock] = {}
        self.seq_no_wanted = 0
        self.__class__.processMessage = self._processMessage_first
    
    # Implement this
    def processMessage(self, msg: DataBlock | Snapshot):
        pass
    
    def _processMessage_first(self, msg: DataBlock | Snapshot) -> None:
        # The first call is always a Snapshot, so this works for this problem.
        # Optimizes out a check for first-time invocation, which we need
        # to properly process Datablocks after the first Snapshot is sent.
        self.disconnected = False
        self.orderBook: OrderBook = msg.book
        # after first Snapshot, we must use asOfSeqNo + 1, which is why we redefine this method
        self.seq_no_wanted = msg.asOfSeqNo
        # redefine processMessage to skip the initial Snapshot logic
        self.__class__.processMessage = self._processMessage_subsequent
    
    
    # This implementation inlines apply_data_blocks()
    # in a production app I would not do this, because readability here is probably
    # better than a few nanoseconds of function call overhead in a Python app
    # and before you say "but nanoseconds cost money in trading!!", I'll remind you that
    # one does not write a trading app in Python when nanoseconds are importnt ;-)
    def _processMessage_subsequent(self, msg: DataBlock | Snapshot) -> None:
        if isinstance(msg, DataBlock):
            if self.disconnected:
                self.data_blocks[msg.seqNo] = msg
                return
            
            if msg.event == Event.DISCONNECT:
                self.orderBook: OrderBook = EMPTY_ORDERBOOK
                self.disconnected = True
                return
            elif msg.seqNo == self.seq_no_wanted:
                # self.orderBook.process_event(msg)
                # inlined:
                target_dict = self.orderBook.bids if msg.isBuy else self.orderBook.asks
                match msg.event:
                    case Event.ADD:
                        target_dict[msg.price] = msg.quantity
                    case Event.CHANGE:
                        target_dict[msg.price] += msg.quantity
                    case Event.DELETE:
                        del target_dict[msg.price]
                self.seq_no_wanted += 1
                return
            else:
                self.data_blocks[msg.seqNo] = msg
        
        else:
            # Snapshot
            self.disconnected = False
            self.orderBook: OrderBook = msg.book
            self.seq_no_wanted = msg.asOfSeqNo + 1
        
        # this code only works with the way the above code is structured
        #self.apply_data_blocks()
        #inlined:
        while (db := self.data_blocks.pop(self.seq_no_wanted, None)) is not None:
            self.seq_no_wanted += 1
            if db.event == Event.DISCONNECT:
                self.processMessage(db)
                break
            else:
                target_dict = self.orderBook.bids if db.isBuy else self.orderBook.asks
                match db.event:
                    case Event.ADD:
                        target_dict[db.price] = db.quantity
                    case Event.CHANGE:
                        target_dict[db.price] += db.quantity
                    case Event.DELETE:
                        del target_dict[db.price]
    
    
    def apply_data_blocks(self):
        seq_no_wanted = self.seq_no_wanted
        while (db := self.data_blocks.pop(seq_no_wanted, None)) is not None:
            seq_no_wanted += 1
            if db.event == Event.DISCONNECT:
                self.processMessage(db)
                break
            else:
                self.orderBook.process_event(db)
        
        self.seq_no_wanted = seq_no_wanted
    

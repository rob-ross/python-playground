# Write your solution here.
# Python version 3.12.3
## All the packages you need to complete this problem are already installed
## for you in our local (sandbox) virtual environment.
from dataclasses import dataclass
from enum import Enum, auto
from typing import MutableMapping, Iterator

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
# This version uses a custom dict class based on a llist and perfect hashes based on seqNo. It works for the
# requirements of this problem but would not scale. We trade memory for performance. O(1) inserts and lookups, but
# faster than Python's dict implementation..... later Rob here and.... nope. dict is implemented in C and is WAY
# faster than anything I can implement in python code!!! This experiment fails. Going back to using dict in next attempt

class DataBlockDict(MutableMapping):
    """
    A custom dictionary-like container optimized for integer keys (SeqNo)
    that are used as direct indices into a list. This trades memory for
    O(1) performance on get/set/del operations. Does not implement resizing.
    Since SeqNo always increases, an optimzation could be to keep an internal
    baseIndex value, so list[N] could represent list[baseIndex+N], etc.
    This implementation includes no error checking
    """
    
    def __init__(self, size:int = 10):
        self._sentinel = object()
        self.data: list[DataBlock | object] = [self._sentinel] * size #  default is 10 hash slots
        self.length: int = 0
    
    def __repr__(self) -> str:
        """Provides a dictionary-like representation for debugging."""
        items = ", ".join(f"{k}: {v}" for k, v in self.items())
        return f"{{{items}}}"
    
    def __setitem__(self, key, value, /):
        if self.data[key] is self._sentinel:
            self.length += 1  # new element
        self.data[key] = value
        
    def __delitem__(self, key, /):
        self.data[key] = self._sentinel
        self.length -= 1
    
    def __getitem__(self, key, /):
        if self.data[key] is self._sentinel:
            raise KeyError(f"Sequence number {key} not found.")
        return self.data[key]
    
    def __len__(self):
        return self.length
    
    def __iter__(self) -> Iterator[SeqNo]:
        for i, value in enumerate(self.data):
            if value is not self._sentinel:
                yield i


class EventStream:
    def __init__(self):
        self.orderBook: OrderBook = EMPTY_ORDERBOOK
        self.disconnected = False
        self.data_blocks: DataBlockDict = DataBlockDict()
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
        # self.apply_data_blocks()
        # redefine processMessage to skip the initial Snapshot logic
        self.__class__.processMessage = self._processMessage_subsequent
    
    
    def _processMessage_subsequent(self, msg: DataBlock | Snapshot) -> None:
        if isinstance(msg, Snapshot):
            self.disconnected = False
            self.orderBook: OrderBook = msg.book
            self.seq_no_wanted = msg.asOfSeqNo + 1
            self.apply_data_blocks()
        else:
            if msg.event == Event.DISCONNECT:
                self.orderBook: OrderBook = EMPTY_ORDERBOOK
                self.disconnected = True
            elif self.disconnected:
                self.data_blocks[msg.seqNo] = msg
            elif msg.seqNo == self.seq_no_wanted:
                self.orderBook.process_event(msg)
                self.seq_no_wanted += 1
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
                target_dict = self.orderBook.bids if db.isBuy else self.orderBook.asks
                match db.event:
                    case Event.ADD:
                        target_dict[db.price] = db.quantity
                    case Event.CHANGE:
                        target_dict[db.price] += db.quantity
                    case Event.DELETE:
                        del target_dict[db.price]
        
        
        self.seq_no_wanted = seq_no_wanted
    

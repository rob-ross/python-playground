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
@dataclass
class DataBlock:
    event: Event
    price: Price | None
    quantity: Quantity | None
    seqNo: SeqNo
    isBuy: bool | None


@dataclass
class OrderBook:
    bids: dict[Price, Quantity]
    asks: dict[Price, Quantity]

@dataclass
class Snapshot:
    book: OrderBook
    asOfSeqNo: SeqNo

EMPTY_ORDERBOOK: OrderBook = OrderBook({},{})

class EventStream:
    def __init__(self):
        self.orderBook: OrderBook = EMPTY_ORDERBOOK
        self.disconnected = False
        self.offline_blocks: dict[SeqNo, DataBlock] = {}
        self.online_blocks: dict[SeqNo, DataBlock] = {}
        self.latestSeqNo: SeqNo = 1
    
    def apply_online_blocks(self):
        seq_no_wanted = self.latestSeqNo
        while seq_no_wanted in self.online_blocks:
            db = self.online_blocks[seq_no_wanted]
            del self.online_blocks[seq_no_wanted]
            seq_no_wanted += 1
            self.latestSeqNo = seq_no_wanted
            if db.event == Event.DISCONNECT:
                self.processMessage(db)
                break
            else:
                self._update_book(db)
        
        
    
    def _update_book(self, db: DataBlock):
        target_dict = self.orderBook.bids if db.isBuy else self.orderBook.asks
        match db.event:
            case Event.ADD:
                target_dict[db.price] = db.quantity
            case Event.CHANGE:
                target_dict[db.price] += db.quantity
            case Event.DELETE:
                del target_dict[db.price]
    
    def processMessage(self, msg: DataBlock | Snapshot) -> None:
        if isinstance(msg, Snapshot):
            self.disconnected = False
            self.orderBook: OrderBook = msg.book
            tempSeqNo = self.latestSeqNo
            for lostSeqNo in range(msg.asOfSeqNo + 1, tempSeqNo):
                self.latestSeqNo = lostSeqNo
                self.processMessage(self.offline_blocks[lostSeqNo])
            self.offline_blocks = {}
            return
        
        if msg.seqNo != self.latestSeqNo:
            self.online_blocks[msg.seqNo] = msg
            return
        
        self.latestSeqNo += 1
        
        if self.disconnected:
            self.offline_blocks[msg.seqNo] = msg
            
        elif msg.event == Event.DISCONNECT:
            self.disconnected = True
            self.orderBook: OrderBook = EMPTY_ORDERBOOK
            self.offline_blocks.clear()
            self.online_blocks.clear()

        self.apply_online_blocks()
        
        
            
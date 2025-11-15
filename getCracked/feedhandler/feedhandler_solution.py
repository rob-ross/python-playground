"""
Custom Market Data Event Stream Implementation
The `EventStream` class maintains an order book that updates incrementally based on incoming `DataBlock` messages.
These messages can arrive out of order either before or after a `DISCONNECT`, so the design ensures:
- Correct processing of orders using `seqNo`
- Temporary storage of out-of-order messages in a min-heap buffer
- Recovery from disconnects and missing data using a dictionary
"""


from dataclasses import dataclass
from enum import Enum, auto
import heapq

type Quantity = int
type Price = float
type SeqNo = int

class Event(Enum):
    DISCONNECT = auto()
    ADD = auto()
    CHANGE = auto()
    DELETE = auto()
    
    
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

class EventStream:
    def __init__(self) -> None:
        self.connected: bool = False
        self.orderBook: OrderBook = OrderBook({}, {})
        self.last_seq_no: SeqNo = 1
        self.buffer: list[tuple[SeqNo, DataBlock]] = []
        self.lost_msg: dict[SeqNo, DataBlock] = {}
    
        
    def processMessage(self, msg: DataBlock | Snapshot) -> None:
        if isinstance(msg, Snapshot):
            self.connected = True
            self.orderBook = msg.book
            tempSeqNo = self.last_seq_no
            for lostSeqNo in range(msg.asOfSeqNo + 1, tempSeqNo):
                self.last_seq_no = lostSeqNo
                self.processMessage(self.lost_msg[lostSeqNo])
            self.lost_msg = {}
            
            
        elif isinstance(msg, DataBlock):
            
            if msg.seqNo != self.last_seq_no:
                heapq.heappush(self.buffer, (msg.seqNo, msg))
                return
            
            self.last_seq_no += 1
        
            if self.connected:
                if msg.event == Event.DISCONNECT:
                    self.connected = False
                    self.orderBook = OrderBook({}, {})
                if msg.price != None:
                    if msg.quantity != None:
                        if msg.event == Event.ADD:
                            if msg.isBuy:
                                self.orderBook.bids[msg.price] = msg.quantity 
                            else:
                                self.orderBook.asks[msg.price] = msg.quantity
                        elif msg.event == Event.CHANGE:
                            if msg.isBuy:
                                self.orderBook.bids[msg.price] += msg.quantity
                            else:
                                self.orderBook.asks[msg.price] += msg.quantity
                    elif msg.event == Event.DELETE:
                        (self.orderBook.bids if msg.isBuy else self.orderBook.asks).pop(msg.price)
            else:
                self.lost_msg[msg.seqNo] = msg
                
            if self.buffer and self.last_seq_no == self.buffer[0][0]:
                    bufferEntry = heapq.heappop(self.buffer)
                    self.processMessage(bufferEntry[1])

"""
### Message Processing Logic
### `Case 1: Snapshot
When a `Snapshot` is received:
1. The stream reconnects (`self.connected = True`).
2. The `OrderBook` is replaced with the snapshot’s book.
3. The `Snapshot` `asOfSeqNo` defines the latest known state.
4. Any lost messages with sequence numbers after the `Snapshot` are processed
5. The `lost_msg` cache is then cleared.

This ensures the order book state is rebuilt correctly from a known baseline.
### `Case 2: DataBlock`

When a `DataBlock` is received:
#### Step 1 – Sequence Validation
- If `msg.seqNo != self.last_seq_no`, the message is out of order → stored in `self.buffer` (min-heap).
- Otherwise, process it immediately and increment `last_seq_no`.
#### Step 2 – Apply Logic if Connected
- If connected:
  - `DISCONNECT` clears the `OrderBook` and mark disconnected.
  - `ADD` inserts new quantity into bids or asks.
  - `CHANGE` modifes existing quantity.
  - `DELETE` removes the price level entirely.
#### Step 3 – If Disconnected
- Messages arriving while disconnected are stored in `self.lost_msg`.
#### Step 4 - Process Buffered Messages
- After processing, check if the next expected message is in the buffer.
- If so, pop and process recursively until the buffer is empty or the next sequence is missing.

This ensures continuous ordering even if multiple messages arrive out of sequence.
----
### Time Complexity

### `min-heap`
- Out of order messages are stored in min-heap buffer (`self.buffer`)
- `O(log n)` insertion and removal time complexity
### `dictionary`
- Lost messages are stored in dictionary (`self.lost_msg`)
- `O(1)` insertion time
- Algorithm for processing lost messages is `O(n)` but is faster than brute forcing through an iterable"
"""

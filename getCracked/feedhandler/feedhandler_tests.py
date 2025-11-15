
import sys

from getCracked.feedhandler.feedhandler6 import EventStream, OrderBook, Snapshot, DataBlock, Event


#SHOWN TESTCASES
def t_AddEvent(eventStream: EventStream) -> None:
    #In Order and Shown Testcase
    snapshot = Snapshot(OrderBook({5: 2, 6: 7}, {20: 5, 12: 1}), 1) #Snapshot As of SeqNo 1
    addDataBlock = DataBlock(Event.ADD, 10, 5, 1, False) #ADD Price: 10 Quantity: 1 SeqNo: 1 in Asks

    eventStream.processMessage(snapshot) #As of SeqNo 1
    eventStream.processMessage(addDataBlock) #SeqNo 1

def t_ChangeEvent(eventStream: EventStream) -> None:
    #In Order and Shown Testcase
    snapshot = Snapshot(OrderBook({5: 15, 6: 7}, {17: 5}), 1) #Snapshot As of SeqNo 1
    changeDataBlock = DataBlock(Event.CHANGE, 5, -7, 1, True) #CHANGE Price: 10 Quantity: 1 SeqNo: 1 in Bids

    eventStream.processMessage(snapshot) #As of SeqNo 1
    eventStream.processMessage(changeDataBlock) #SeqNo 1

def t_DeleteEvent(eventStream: EventStream) -> None:
    #In Order and Shown Testcase
    snapshot = Snapshot(OrderBook({3: 4, 6: 7}, {17: 5}), 1) #Snapshot As of SeqNo 1
    deleteDataBlock = DataBlock(Event.DELETE, 6, None, 1, True) #DELETE Price: 6  SeqNo: 1 in Bids

    eventStream.processMessage(snapshot) #As of SeqNo 1
    eventStream.processMessage(deleteDataBlock) #SeqNo 1
    


#HIDDEN TESTCASES
def t_AllEvents(eventStream: EventStream) -> None:
    #In Order and Hidden Testcase
    snapshot = Snapshot(OrderBook({20: 2, 5: 7}, {3: 20}), 1) #Snapshot As of SeqNo 1
    deleteDataBlock = DataBlock(Event.DELETE, 20, None, 1, True) #DELETE Price: 20 SeqNo: 1 in Bids
    addDataBlock = DataBlock(Event.ADD, 20.5, 3, 2, False) #ADD Price: 20.5 Quantity: 3 SeqNo: 2 in Asks
    changeDataBlock = DataBlock(Event.CHANGE, 20.5, -2, 3, False) #CHANGE Price: 20.5 Quantity: -2 SeqNo: 3 in Asks

    eventStream.processMessage(snapshot) #As of SeqNo 1
    eventStream.processMessage(deleteDataBlock) #SeqNo 1
    eventStream.processMessage(addDataBlock) #SeqNo 2
    eventStream.processMessage(changeDataBlock) #SeqNo 3
    
def t_Disconnect(eventStream: EventStream) -> None:
    #In Order and Hidden Testcase
    snapShot_1 = Snapshot(OrderBook({1: 3}, {}), 1) #Snapshot As of SeqNo 1
    changeDataBlock = DataBlock(Event.CHANGE, 1, 3, 1, True) #CHANGE Price: 3 Quantity: 3 SeqNo: 1 in Bids
    disconnectDataBlock = DataBlock(Event.DISCONNECT, None, None, 2, None) #DISONNECT SeqNo: 2
    changeDataBlock_2 = DataBlock(Event.CHANGE, 1, 5, 3, True) #CHANGE Price: 3 Quantity: 5 SeqNo: 3 in Bids
    deleteDataBlock = DataBlock(Event.DELETE, 5, None, 4, False) #DELETE Price: 5 SeqNo 4 in Asks
    snapShot_2 = Snapshot(OrderBook({1: 10}, {5: 2, 6: 3}), 3) #Snapshot As of SeqNo 3

    eventStream.processMessage(snapShot_1) #As of SeqNo 1
    eventStream.processMessage(changeDataBlock) #SeqNo 1
    eventStream.processMessage(disconnectDataBlock) #SeqNo 2
    eventStream.processMessage(changeDataBlock_2) #Seq No 3 LOST MESSSAGE
    eventStream.processMessage(deleteDataBlock) #Seq No 4 LOST MESSAGE
    eventStream.processMessage(snapShot_2) #As of SeqNo 3 
    
def t_OutOfOrderEvents(eventStream: EventStream) -> None:
     #Out of Order and Hidden Testcase
     snapshot = Snapshot(OrderBook({5: 2}, {12: 1}), 1) #Snapshot As of SeqNo 1
     deleteDataBlock = DataBlock(Event.DELETE, 20, None, 3, False) #DELETE Price: 20 SeqNo: 3 in  Asks
     changeDataBlock = DataBlock(Event.CHANGE, 20, 3, 2, False) #CHANGE Price: 20 Quantity: 3 SeqNo 2 in Asks
     addDataBlock = DataBlock(Event.ADD, 20, 10, 1, False) #ADD Price: 20 Quantity: 10 SeqNo 1 in Asks
     changeDataBlock_2 = DataBlock(Event.CHANGE, 5, 3, 4, True) #CHANGE Price: 5 Quantity: 3 SeqNo: 4 in Bids

     eventStream.processMessage(snapshot) #As of SeqNo 1
     eventStream.processMessage(deleteDataBlock) #SeqNo 3
     eventStream.processMessage(changeDataBlock) #SeqNo 2
     eventStream.processMessage(addDataBlock) #SeqNo 1
     eventStream.processMessage(changeDataBlock_2) #SeqNo 4

def t_OutOfOrderLostMessages(eventStream: EventStream) -> None:
    #Out of Order and Hidden Testcase
    snapShot_1 = Snapshot(OrderBook({}, {}), 1) #Snapshot as of SeqNo 1
    disconnectDataBlock = DataBlock(Event.DISCONNECT, None, None, 1, None) #DISCONNECT SeqNo: 1
    changeDataBlock = DataBlock(Event.CHANGE, 5, 5, 4, True) #CHANGE Price: 5 Quantity: 5 SeqNo: 4 in Bids
    changeDataBlock_2 = DataBlock(Event.CHANGE, 5, -3, 3, True) #CHANGE Price: 5 Quantity: -3 SeqNo: 3 in Bids
    addDataBlock = DataBlock(Event.ADD, 1, 20, 2, False) #ADD Price: 1 Quantity: 20 SeqNo: 2 in Asks
    addDataBlock_2 = DataBlock(Event.ADD, 19, 9, 5, True) #ADD Price: 19 Quantity: 9 SeqNo: 5 in Bids
    snapShot_2 = Snapshot(OrderBook({5: 20}, {}), 3) #Snapshot as of SeqNo 3

    eventStream.processMessage(snapShot_1) #As of SeqNo 1
    eventStream.processMessage(disconnectDataBlock) #SeqNo 1
    eventStream.processMessage(changeDataBlock) #SeqNo 4
    eventStream.processMessage(changeDataBlock_2) #SeqNo 3
    eventStream.processMessage(addDataBlock) #SeqNo 2
    eventStream.processMessage(addDataBlock_2) #SeqNo 5
    eventStream.processMessage(snapShot_2) #As of SeqNo 3

def t_MultipleDisconnects(eventStream: EventStream) -> None:
    #Out of Order and Hidden Testcase
    snapShot_1 = Snapshot(OrderBook({}, {}), 1) #Snapshot as of SeqNo 1
    disconnectDataBlock = DataBlock(Event.DISCONNECT, None, None, 4, None) #DISCONNECT SeqNo 4
    disconnectDataBlock_2 = DataBlock(Event.DISCONNECT, None, None, 1, None) #DISCONNECT SeqNo 1
    changeDataBlock = DataBlock(Event.CHANGE, 1, 5, 2, True) #CHANGE Price: 1 Quantity: 5 SeqNo 2
    snapShot_2 = Snapshot(OrderBook({4:1}, {8:9}), 2) #Snapshot as of SeqNo 2
    addDataBlock = DataBlock(Event.ADD, 5, 10, 3, True) #ADD Price: 5 Quantity: 10 SeqNo 3 in Bids
    addDataBlock_2 = DataBlock(Event.ADD, 5, 9, 5, False) #ADD price: 5 Quantity: 9 SeqNo 5 in Asks
    snapShot_3 = Snapshot(OrderBook({1: 3}, {}), 4) #Snapshot as of SeqNo 4

    eventStream.processMessage(snapShot_1) #As of SeqNo 1
    eventStream.processMessage(disconnectDataBlock) #SeqNo 4
    eventStream.processMessage(disconnectDataBlock_2) #Seq No 1
    eventStream.processMessage(changeDataBlock) #SeqNo 2
    eventStream.processMessage(snapShot_2) #As of SeqNo 2
    eventStream.processMessage(addDataBlock) #SeqNo 3
    eventStream.processMessage(addDataBlock_2) #SeqNo 5
    eventStream.processMessage(snapShot_3) #As of SeqNo 4


def main(testCase: str) -> None:
    eventStream = EventStream()
    actual: OrderBook = OrderBook({},{})
    expected: OrderBook = OrderBook({},{})
    #SHOWN TEST CASES
    if testCase == 'testAddEvent':
        t_AddEvent(eventStream)
        finalOrderBook = OrderBook(bids={5: 2, 6: 7}, asks={20: 5, 12: 1, 10: 5})
        expected = finalOrderBook
        actual = eventStream.orderBook
        #print(eventStream.orderBook == finalOrderBook, end="")
    elif testCase == 'testChangeEvent':
        t_ChangeEvent(eventStream)
        finalOrderBook = OrderBook(bids={5: 8, 6: 7}, asks={17: 5})
        expected = finalOrderBook
        actual = eventStream.orderBook
        #print(eventStream.orderBook == finalOrderBook, end="")
    elif testCase == 'testDeleteEvent':
        t_DeleteEvent(eventStream)
        finalOrderBook = OrderBook({3: 4}, {17: 5})
        expected = finalOrderBook
        actual = eventStream.orderBook
        #print(eventStream.orderBook == finalOrderBook, end="")


    #HIDDEN TEST CASES
    elif testCase == 'testAllEvents':
        t_AllEvents(eventStream)
        finalOrderBook = OrderBook(bids={5: 7}, asks={3: 20, 20.5: 1})
        expected = finalOrderBook
        actual = eventStream.orderBook
        #print(eventStream.orderBook == finalOrderBook, end="")
    elif testCase == 'testDisconnect':
        t_Disconnect(eventStream)
        finalOrderBook = OrderBook(bids={1: 10}, asks={6: 3})
        expected = finalOrderBook
        actual = eventStream.orderBook
        #print(eventStream.orderBook == finalOrderBook, end="")
    elif testCase == 'testOutOfOrderEvents':
        t_OutOfOrderEvents(eventStream)
        expected = OrderBook(bids={5: 5}, asks={12: 1})
        actual = eventStream.orderBook
        #print(eventStream.orderBook == OrderBook(bids={5: 5}, asks={12: 1}), end="")
    elif testCase == 'testOutOfOrderLostMessages':
        t_OutOfOrderLostMessages(eventStream)
        expected = OrderBook(bids={5: 25, 19: 9}, asks={})
        actual = eventStream.orderBook
        #print(eventStream.orderBook == OrderBook(bids={5: 25, 19: 9}, asks={}), end="")
    elif testCase == 'testMultipleDisconnects':
        t_MultipleDisconnects(eventStream)
        expected = OrderBook({1: 3}, {5:9})
        actual = eventStream.orderBook
        #print(eventStream.orderBook == OrderBook({1: 3}, {5:9}), end="")

    print(f"testCase: {testCase} {'Passed' if actual == expected else 'Failed'}")
    print(f"actual: {actual}")
    print(f"expected: {expected}\n")
    return

if __name__ == '__main__':
    if len(sys.argv) > 1:
        testCase = (sys.argv[1])
        main(testCase)
    else:
        tests = ["testAddEvent", "testChangeEvent", "testDeleteEvent", "testAllEvents", "testDisconnect", "testOutOfOrderEvents", "testOutOfOrderLostMessages", "testMultipleDisconnects"]
       # tests = ["testChangeEvent"]
        for test in tests:
            main(test)


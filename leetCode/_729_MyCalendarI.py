"""
729. My Calendar I
Medium

Hint
You are implementing a program to use as your calendar. We can add a new event if adding the event will not cause a double booking.

A double booking happens when two events have some non-empty intersection (i.e., some moment is common to both events.).

The event can be represented as a pair of integers startTime and endTime that represents a booking on the half-open interval [startTime, endTime), the range of real numbers x such that startTime <= x < endTime.

Implement the MyCalendar class:

MyCalendar() Initializes the calendar object.
boolean book(int startTime, int endTime) Returns True if the event can be added to the calendar successfully without causing a double booking. Otherwise, return False and do not add the event to the calendar.
 

Example 1:

Input
["MyCalendar", "book", "book", "book"]
[[], [10, 20], [15, 25], [20, 30]]
Output
[null, True, False, True]

Explanation
MyCalendar myCalendar = new MyCalendar();
myCalendar.book(10, 20); // return True
myCalendar.book(15, 25); // return False, It can not be booked because time 15 is already booked by another event.
myCalendar.book(20, 30); // return True, The event can be booked, as the first event takes every time less than 20, but not including 20.
 

Constraints:

0 <= start < end <= 10**9
At most 1000 calls will be made to book.
"""
from bisect import bisect_left

START = 0
END = 1
class MyCalendar:
    def __init__(self):
        # schedule is maintained in sorted order and merged when events are continuous
        self.schedule: list[tuple[int,int]] = []
    
    
    def book(self, start_time: int, end_time: int) -> bool:
        # Optimization: Pass the tuple directly to bisect_left.
        # This avoids the overhead of the lambda function callback for every comparison.
        # Tuples are compared element-by-element, which maintains the sort by start_time.
        index = bisect_left(self.schedule, (start_time, end_time))
        
        # Check for overlap with the event immediately following the insertion point
        if index < len(self.schedule) and self.schedule[index][START] < end_time:
            return False
            
        # Check for overlap with the event immediately preceding the insertion point
        if index > 0 and self.schedule[index - 1][END] > start_time:
            return False
            
        self.schedule.insert(index, (start_time, end_time))
        
        # Merge with next if abutting
        if index + 1 < len(self.schedule) and self.schedule[index][END] == self.schedule[index + 1][START]:
            self.schedule[index] = (self.schedule[index][START], self.schedule[index + 1][END])
            self.schedule.pop(index + 1)
        
        # Merge with prev if abutting
        if index > 0 and self.schedule[index - 1][END] == self.schedule[index][START]:
            self.schedule[index - 1] = (self.schedule[index - 1][START], self.schedule[index][END])
            self.schedule.pop(index)
            
        return True

    def display_schedule_block(self) -> None:
        print(self.schedule)
    



class MyCalendar1:
    
    def __init__(self):
        # This only works for small ranges. 
        self.time_block = [False] * 110
    
    
    def book(self, startTime: int, endTime: int) -> bool:
        if self.time_block[startTime] or self.time_block[endTime -1]:
            return False
        
        if any(self.time_block[i] for i in range(startTime + 1, endTime -2)):
            return False
        
        self.time_block[startTime:endTime] = [True] * (endTime - startTime)
        return True

    def display_schedule_block(self) -> None:
        header1 = "".join( [ f"{i:<10}" if not i % 10 else '' for i in range(110)] )
        header2 = "".join( [ str(i % 10) for i in range(110)] )
        block = "".join( [ 'x' if b else ' '  for b in self.time_block ] )
        print(header1)
        print(header2)
        print(block)



# Your MyCalendar object will be instantiated and called as such:
# obj = MyCalendar()
# param_1 = obj.book(startTime,endTime)


def t1():
    myCalendar = MyCalendar()
    assert myCalendar.book(10, 20) # return True
    myCalendar.display_schedule_block()
    result = myCalendar.book(15, 25) # return False, It can not be booked because time 15 is already booked by another event.
    myCalendar.display_schedule_block()
    assert result == False
    
    assert myCalendar.book(20, 30) # return True, The event can be booked, as the first event takes every time less than 20, but not including 20.
    myCalendar.display_schedule_block()



def t3() -> None:
    times = [[97,100],[33,51],[89,100],[83,100],[75,92],[76,95],[19,30],[53,63],[8,23],[18,37],[87,100],[83,100],[54,67],[35,48],[58,75],[70,89],[13,32],[44,63],[51,62],[2,15]]
    expected_results = [True,True,False,False,True,False,True,True,False,False,False,False,False,False,False,False,False,False,False,True]
    
    assert len(times) == len(expected_results)
    print(f"test cases: {len(times)}")
    myCalendar = MyCalendar()
    loop_counter: int = 0
    for (start_time, end_time), expected in zip(times, expected_results):
        loop_counter += 1
        actual = myCalendar.book(start_time, end_time)
        print(f"{loop_counter}: ")
        myCalendar.display_schedule_block()
        print(f"can schedule {(start_time, end_time)}? : {actual}: expected = {expected}")
        assert actual == expected
        
        


def main() -> None:
    t3()
    

if __name__ == '__main__':
    main()

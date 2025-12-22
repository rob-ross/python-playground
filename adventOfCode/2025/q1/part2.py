import enum
import os
from pathlib import Path


class Direction(enum.Enum):
    LEFT = -1
    RIGHT = +1
    
    def __repr__(self) -> str:
        return f"Direction(name={repr(self.name)})"

class Turn:
    direction: Direction
    clicks: int
    
    def __init__(self, direction: Direction, clicks: int):
        super().__init__()
        self.direction = direction
        self.clicks = clicks
    
    def __repr__(self) -> str:
        return f"Turn(direction={self.direction}, clicks={self.clicks})"
    
    def __str__(self) -> str:
        prefix = "L" if self.direction is Direction.LEFT else "R"
        return f"{prefix} {self.clicks:<4}"

class Dial:
    
    def __init__(self, position: int = 50):
        self.position = position
        self.zero_ends = 0
        self.zero_clicks = 0
        print(f"Initial position: {self.position}")
    
    def turn(self, turn: Turn):
        sign: int = turn.direction.value
        new_position = self.position + sign * turn.clicks
        new_position_normalized = new_position % 100
        if new_position_normalized == 0:
            self.zero_ends += 1
        
        self.calc_zero_clicks(turn)
        # print(f"turning dial, {turn=}, old pos={self.position}, new pos={new_position_normalized}, {self.zero_ends=}, {self.zero_clicks=}")
        self.position = new_position_normalized
    
    
    def calc_zero_clicks2(self, turn: Turn) -> None:
        """Alternate method that tried not to use conditional checks for the direction of turn. This method works correctly,
        but I still needed a special check for the sign of the turn"""
        sign: int = turn.direction.value
        modulo = 100
        # experimental:
        # when turning left, we mirror the dial around 0 so that the coordinates are all negative and increase 
        # towards negative infinity when turning the dial left
        if sign < 0:
            pos = 0 if self.position == 0 else -(modulo - self.position)
            new_position = pos - turn.clicks
        else:
            new_position = self.position + sign * turn.clicks
        
        quotient  = (new_position /  modulo)
        zero_crossings: int = abs(int(quotient ))
        self.zero_clicks += zero_crossings
        
        # print(f"        {new_position} /  {modulo} = {quotient}, ")
        # new_position_normal = (self.position + sign * turn.clicks) % 100
        # print(f"  turn={turn}: position= {self.position:>3}, {new_position_normal=:>3} | {new_position=:>4},  {zero_crossings=:>3}, zero clicks= {self.zero_clicks}")
    
    def calc_zero_clicks(self, turn: Turn) -> None:
        """Final version. Even though I have a special check for Direction, the code is still compact, so I like it."""
        sign: int = turn.direction.value
        new_position = self.position + sign * turn.clicks
        zero_crossings: int = abs(int(new_position / 100))
        if turn.direction is Direction.LEFT:
            if new_position <= 0 < self.position:
                zero_crossings +=1
        self.zero_clicks += zero_crossings
                
        # new_position_normal = (self.position + sign * turn.clicks) % 100
        # print(f"  turn={turn}: position= {self.position:>3}, {new_position_normal=:>3} | {new_position=:>4},  {zero_crossings=:>3}, zero clicks= {self.zero_clicks}")



PATH = os.path.dirname(__file__)
DATA_FILE_NAME = "the_combination.txt"
TEST_FILE_NAME = "test_file.txt"

def get_combination_turns() -> list[Turn]:
    turns: list[Turn] = []
    data_file_path = Path(PATH, TEST_FILE_NAME)
    print(f"{data_file_path=}")
    with open(data_file_path, mode='r', encoding="UTF-8") as input_file:
        for line in input_file:
            line = line.strip()
            direction = Direction.LEFT if line.startswith("L") else Direction.RIGHT
            turns.append(Turn(direction, int(line[1:])) )
    
    return turns

def main() -> None:
    turns: list[Turn] = get_combination_turns()
    dial = Dial(50)
    for turn in turns:
        dial.turn(turn)
    print(f"{dial.position=}, zero ends:{dial.zero_ends}, zero clicks:{dial.zero_clicks}")
    # correct answer (test data): dial.position=32, zero ends:3, zero clicks:6


if __name__ == '__main__':
    main()




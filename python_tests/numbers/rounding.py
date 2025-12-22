import math


def t_round_pi() -> None:
    print(f"{round(math.pi)=}")  # banker's rounding: rounds to 3
    round_pi = round(math.pi)
    print(f"{range(0, round_pi)}")  # range(0, 3)
    range_0_3 = range(0,round_pi)
    # type(range_0_3 + 1)  #  error, can't add a range and int



def main() -> None:
    t_round_pi()
    
    
if __name__ == '__main__':
    main()
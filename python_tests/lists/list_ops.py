
def sorting():
    nums = [4,1,3,2]
    print(f"{nums=}")
    rev = reversed(nums)
    print(f"{type(rev)=}")
    sorted1 = sorted(rev)  # sorted returns a list. reversed returns an iterator. 
    sorted2 = sorted(rev)
    print(f"{type(sorted1)=}, {type(sorted2)=}")
    print(f"{sorted1=}, {sorted2=}") 
    print(f"{sorted1 == sorted2=}")  # returns False. 
    # The first sorted(rev) call exhausts the rev iterator. The second sorted(rev) returns an empty list. 



def main():
    sorting()


if __name__ == '__main__':
    main()

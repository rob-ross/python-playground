
import random
import os
import time

SUITS = ["♣", "♦", "♥", "♠"]
RANKS = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
DEALER_CARDS = []
PLAYER_CARDS = []
DECK = []

for suit in SUITS:
    for rank in RANKS:
        card = (suit, rank)
        DECK.append(card)
DECK_COPY = DECK.copy()

def draw() -> tuple:
    """DRAWS A CARD"""
    card = random.choice(DECK_COPY)
    DECK_COPY.remove(card)
    return card

def clear_screen() -> None:
    """Clear terminal by calling this function"""
    os.system("cls" if os.name == "nt" else "clear")

def first_deal() -> None:
    """First deal logic"""
    DEALER_CARDS.append(("?","?"))
    DEALER_CARDS.append(draw())
    PLAYER_CARDS.append(draw())
    PLAYER_CARDS.append(draw())

def cards_print(list) -> None:
    """Cards print logic"""
    SUIT_LIST1 = []
    SUIT_LIST2 = []
    RANK_LIST = []
    LENGTH = len(list)
    
    print("🧙‍♂ Dealer cards")
    for i in list:
        suit = i[0]
        rank = i[1]
        SUIT_LIST1.append(f"|{suit}  |")
        SUIT_LIST2.append(f"|  {suit}|")
        RANK_LIST.append(f"| {rank} |")
    print("+---+"*LENGTH)
    print("".join(SUIT_LIST1))
    print("".join(RANK_LIST))
    print("".join(SUIT_LIST2))
    print("+---+"*LENGTH)

def player_sum() -> int:
    """Player sum logic"""
    PLAYER_SUM_LIST = []
    PS = 0
    
    for i in PLAYER_CARDS:
        rank = i[1]
        PLAYER_SUM_LIST.append(rank)
    for i in PLAYER_SUM_LIST:
        if i == "A":
            PS = PS + 11
        elif i == "J" or i == "Q" or i == "K":
            PS = PS + 10
        else:
            PS = PS + int(i)
    
    SUM=ace(PLAYER_SUM_LIST)
    if SUM != 0:
        if PS > 21:
            PS = PS - (10*SUM)
    return PS

def dealer_sum() -> int:
    """Dealer sum logic"""
    DEALER_SUM_LIST = []
    DS = 0
    
    for i in DEALER_CARDS:
        rank = i[1]
        DEALER_SUM_LIST.append(rank)
    for i in DEALER_SUM_LIST:
        if i == "A":
            DS = DS + 11
        elif i == "J" or i == "Q" or i == "K":
            DS = DS + 10
        else:
            DS = DS + int(i)
    
    SUM=ace(DEALER_SUM_LIST)
    if SUM != 0:
        if DS > 21:
            DS = DS - (10*SUM)
    return DS

def hit() -> None:
    """Hit logic"""
    PLAYER_CARDS.append(draw())
    clear_screen()
    cards_print(DEALER_CARDS)
    cards_print(PLAYER_CARDS)
    
    PS = player_sum()
    if not PS == 21:
        if PS > 21:
            gameover()
            playagain()
    elif PS == 21:
        win()
        playagain()
    
    decision()

def stand() -> None:
    """Stand logic"""
    DEALER_CARDS.pop(0)
    DEALER_CARDS.append(draw())
    clear_screen()
    cards_print(DEALER_CARDS)
    cards_print(PLAYER_CARDS)
    
    DS = dealer_sum()
    if not DS == 21:
        if DS > 21:
            win()
            playagain()
    elif DS == 21:
        gameover()
        playagain()
    
    if DS >= 16:
        dealer_hit()
    else:
        dealer_stand()

def dealer_hit() -> None:
    """Dealer hit logic"""
    DEALER_CARDS.append(draw())
    clear_screen()
    cards_print(DEALER_CARDS)
    cards_print(PLAYER_CARDS)
    
    DS = dealer_sum()
    if DS != 21:
        if DS > 21:
            win()
            playagain()
    elif DS == 21:
        gameover()
        playagain()
    
    dealer_hit()

def dealer_stand() -> None:
    """Dealer stand logic"""
    DS = dealer_sum()
    PS = player_sum()
    clear_screen()
    cards_print(DEALER_CARDS)
    cards_print(PLAYER_CARDS)
    
    if PS > DS:
        win()
        playagain()
    else:
        gameover()
        playagain()

def decision() -> None:
    """hit or stand decision logic"""
    
    DECISION = input("hit or stand(H/S):").lower()
    
    if DECISION == "h":
        hit()
    elif DECISION == "s":
        stand()
    else:
        print("wrong input")
        playagain()

def playagain()->None:
    DEALER_CARDS.clear()
    PLAYER_CARDS.clear()
    DECK_COPY = []
    DECK_COPY = DECK.copy()
    x=input("do you want to play again?(y)")
    if x == 'y':
        main()
    else:
        quit()

def win():
    
    print("")
    print("X             X  XXX  XX    X")
    print("XX     X     XX  XXX  XXX   X")
    print(" XX   XXX   XX   XXX  X XX  X")
    print("  XX XX XX XX    XXX  X  XX X")
    print("   XXX   XXX     XXX  X   XXX")
    print("    X     X      XXX  X    XX")
    print("")

def ace(x):
    SUM = 0
    for i in x:
        if "A" in rank:
            SUM = SUM + 1
    return SUM


def gameover():
    
    print("")
    print("XXXXX  XXXX X   X XXX  XXXX X  X XXXX XXXX")
    print("X      X  X XX XX X    X  X X  X X    X  X")
    print("X  XXX XXXX X X X XX   X  X X  X XXX  XXX ")
    print("X    X X  X X   X X    X  X  XX  X    X  X")
    print("XXXXXX X  X X   X XXX  XXXX  XX  XXXX X  X")
    print("")


def main():
    time.sleep(2)
    clear_screen()
    #first deal logic
    first_deal()
    cards_print(DEALER_CARDS)
    cards_print(PLAYER_CARDS)
    
    PS = player_sum()
    if not PS == 21:
        if PS > 21:
            gameover()
            playagain()
    elif PS == 21:
        win()
        playagain()
    
    decision()


main()
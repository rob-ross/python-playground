def make_deck() -> list[ dict[str, str] ]:
    deck = []
    prefix = '+---+\n|'
    infix = '{suit}  |\n| {rank} |\n|  {suit}'
    suffix = '|\n+---+'
    for suit in ['♥', '♦', '♠', '♣']:
        suit_dict = {}
        for rank in [ 'A'] + [ str(i) for i in range(2,11) ] + ['J', 'Q', 'K']:
            if rank == '10':
                infix_10 = '{suit}   |\n| {rank} |\n|   {suit}'  # extra space for the double-digit '10' label
                suit_dict[rank] = f"{prefix.replace('+-', '+--')}{infix_10.format(suit=suit, rank=rank.ljust(1))}{suffix.replace('+-','+--')}"
            else:
                suit_dict[rank] = f"{prefix}{infix.format(suit=suit, rank=rank.ljust(1))}{suffix}"
        
        deck.append(suit_dict)
        
    return deck

def display_deck(deck: list[dict[str, str]]) -> None:
    for suit in deck:
        # Split each card string into a list of lines
        cards_lines = [card.split('\n') for card in suit.values()]
        
        # Zip the lines together to print row by row.
        # zip(*cards_lines) takes the 1st line of all cards, then the 2nd, etc.
        for lines in zip(*cards_lines):
            print(" ".join(lines))
        print()  # Add a newline between suits


def display_deck_vertically(deck: list[dict[str, str]]) -> None:
    for suit in deck:
        for k, v in suit.items():
            print(f"{k}:\n{v}")   

def main():
    deck = make_deck()
    display_deck(deck)




if __name__ == '__main__':
    main()
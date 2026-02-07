
""" randomizing shuffle strategies."""
import math

import random
import os
import contextlib
import numpy as np
from scipy.stats import chisquare


def card_shuffle(list_: list[int]):
    """Shuffle the list in place using a typical card-shuffling algorithm.
    The deck is cut in half. The cards are then interleaved, one from each half, to create a new order. 1-4 cards
    from the top half are interleaved with 1-4 cards from the bottom half. After 10 such passes, the deck is shuffled..
    
    """
    left_index_min = 0
    right_index_max = len(list_) - 1
    
    for shuffles in range(0, 10):  #  7 full shuffles are supposed to be sufficient 
        mid_index = ((left_index_min + right_index_max) // 2) + random.randint( math.floor(-len(list_) * .1), math.ceil(len(list_) * .1))
        left_index_max = mid_index
        right_index_min = mid_index + 1
        
        total_left_cards = left_index_max - left_index_min + 1
        total_right_cards = right_index_max - right_index_min + 1
        
        # print(f"{left_index_min=}, {left_index_max=}, {total_left_cards=}, {mid_index=}, {right_index_min=}, {right_index_max=}, {total_right_cards=}")
        
        left_index = 0
        right_index = right_index_max
     
    
        shuffled_list = []

        
        while left_index < left_index_max and right_index > right_index_min:
            left_end = min( left_index_max, (random.randint(0,2) + left_index + 1) )        
            right_end = max( right_index_min, right_index - random.randint(1,3)) 
            
            # print(f"{left_index=}, {left_end=},  {list_[ left_index: left_end]}, {right_index=}, {right_end=},  {list_[ right_index: right_end: -1 ]},")
            
            if random.randint(0,1) == 0:
                # bottoms first
                shuffled_list.extend(list_[ right_index: right_end: -1 ])
                shuffled_list.extend(list_[ left_index: left_end])
            else:
                # tops first
                shuffled_list.extend(list_[ left_index: left_end])
                shuffled_list.extend(list_[ right_index: right_end: -1 ])
            
            left_index = left_end
            right_index = right_end 
        
        # print(f"after loop: {top_cards_index=}, {top_end=}, {bottom_cards_index=},  {bottom_end=}, {list_[ top_cards_index: total_top_cards]=}, {list_[ bottom_cards_index: mid_index: -1]=}")
    
        if left_index <= left_index_max:
            shuffled_list.extend(list_[left_index: left_index_max + 1])
        if right_index >= right_index_min:
            shuffled_list.extend(list_[right_index: right_index_min - 1 : -1])
        
        list_ = shuffled_list
        print(f"{len(list_)   =}, {list_}")
            
    return list_     
                

def fisher_yates_shuffle(list_: list[int]):
    """Standard Fisher-Yates shuffle. Returns a randomly shuffled copy of the input array."""
    shuffled: list[int] = list(list_)
    for _ in range(0, 2):
        # we shuffle twice to increase randomness
        # shuffled = list(list_)
        for i in range(len(shuffled) - 1, 0, -1):
            j = random.randint(0, i)
            shuffled[i], shuffled[j] = shuffled[j], shuffled[i]
            
    return shuffled

def verify_is_sorted(list_: list[int]) -> bool:
    """Verify if a list is sorted in ascending order."""
    return all(list_[i] <= list_[i + 1] for i in range(len(list_) - 1))

def test_randomness(shuffle_func, num_trials=10000):
    """
    Tests the randomness of a shuffle function using Chi-Squared analysis.
    """
    print(f"Testing randomness of: {shuffle_func.__name__} ({num_trials:,} trials)")
    deck_size = 52
    counts = np.zeros((deck_size, deck_size), dtype=int)
    
    # Suppress stdout to hide print statements from the shuffle function during testing
    with open(os.devnull, 'w') as fnull:
        with contextlib.redirect_stdout(fnull):
            for _ in range(num_trials):
                deck = list(range(deck_size))
                shuffled = shuffle_func(deck)
                for i, card in enumerate(shuffled):
                    counts[card][i] += 1

    # Chi-Squared Test
    # We expect each card to appear in each position roughly (num_trials / 52) times.
    expected_count = num_trials / deck_size
    print(f"  For {num_trials:,} trials, the expected count for any card in any position is ~{expected_count:.2f}.")

    biased_cards = 0
    for i in range(deck_size):
        # Check the distribution of where card 'i' landed across all positions
        _, p_value = chisquare(counts[i])
        if p_value < 0.05: # Statistically significant deviation
            biased_cards += 1
            
    print(f"  Biased cards (p < 0.05): {biased_cards}/{deck_size}")
    """    
    The p-value of 0.05 means we expect to see a "biased" result due to random chance
    in about 5% of cases. For 52 cards, that's about 2.6 false positives (52 * 0.05).
    A threshold of 5 provides a safe margin above this expected statistical noise.
    """
    if biased_cards > 5:
        print("  Conclusion: Likely BIASED")
    else:
        print("  Conclusion: Appears RANDOM")

def t1():
    nums = list(range(52))
    print(f"{len(nums)=    }, {nums}")
    shuffled = card_shuffle(nums)
    
    print(f"\n{len(nums)=    }, {nums}")
    print(f"sorted:       {len(shuffled)}, {sorted(shuffled)}")
    print(f"{len(shuffled)=}, {shuffled}")    

def main():
    print("\n--- Statistical Randomness Test ---")
    num_trials = 10_000_000  # for 10 million, takes a few minutes to run
    # test_randomness(card_shuffle, num_trials)
    test_randomness(fisher_yates_shuffle, num_trials)
    
    """Output:
    --- Statistical Randomness Test ---
    Testing randomness of: fisher_yates_shuffle (10,000,000 trials)
      For 10000000 trials, the expected count for any card in any position is ~192307.69.
      Biased cards (p < 0.05): 5/52
      Conclusion: Appears RANDOM
    """

if __name__ == '__main__':
    main()    
This is a classic algorithmic evolution! You've started with the **Two Sum** problem, which you've solved beautifully with the $O(n \log n)$ (due to sorting) two-pointer approach in `two_sum.py`.

As you move from 2 numbers to $N$ numbers, the problem shifts into a much more complex category known as the **Subset Sum Problem** or the **$k$-Sum Problem**.

Here is how the complexity evolves as you add more numbers:

### 1. The 3-Sum Problem ($N=3$)
If you want to find three numbers that sum to 100, the "Two Pointer" trick actually still works! You just have to "fix" one number first:
*   **Algorithm**: Loop through the list once. For every number `x`, treat the *rest* of the list as a Two-Sum problem where the new target is `100 - x`.
*   **Complexity**: Since you run a Two-Pointer search ($O(n)$) for every element in the list ($n$ times), the complexity becomes **$O(n^2)$**.

### 2. The General $N$-Sum Problem (Fixed $N$)
For any fixed $N$, you can keep nesting these loops.
*   **3-Sum**: $O(n^2)$
*   **4-Sum**: $O(n^3)$
*   **$k$-Sum**: **$O(n^{k-1})$**

As you can see, this gets very slow very quickly as $k$ (the number of items in the combination) grows.

### 3. The "Any Number of items" Problem (Subset Sum)
If your goal is to find **all combinations of any size** that add up to 100, you have entered the territory of the **Subset Sum Problem**, which is **NP-Complete**.

Remember our discussion about Bogosort and "Combinatorial Explosion"? This is where it hits you in a practical way.
*   If you have a list of $n$ numbers, there are **$2^n$** possible subsets.
*   For a list of 100 numbers, $2^{100}$ is a massive number (about $1.26 \times 10^{30}$).
*   Trying every combination would be like a slightly faster version of Bogosort—it would take thousands of years.

### How to solve it efficiently (The "Gauss-like" Shortcut)
Since you are specifically looking for numbers that add up to **100**, you can use **Dynamic Programming** (which I see you're exploring in your `knapsack.py` file!).

Instead of pointers, you can build a table (or a dictionary) where the keys are the "sums found so far":
1.  Start with a sum of 0.
2.  For each number in your list, add it to all current sums you've found.
3.  If a new sum exceeds 100, throw it away.
4.  If a sum equals 100, you found a combination!

**Complexity**: This shifts the complexity from $O(2^n)$ (based on the number of elements) to **$O(n \times \text{Target})$**. Since your target is only 100, this becomes extremely fast!

### Summary
*   **For 2 numbers**: Two pointers are perfect ($O(n \log n)$).
*   **For 3-4 numbers**: Nested Two Pointers are great ($O(n^2)$ or $O(n^3)$).
*   **For any number of items**: Use Dynamic Programming to avoid the "Bogosort" trap of $2^n$ combinations.

In your `factory2.py` code, the `find_shortest_combination` function uses `itertools.combinations` in a loop. That is a **Brute Force** approach—it works for small sets, but if you gave it a list of 100 lights, that loop would never finish
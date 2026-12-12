"""
core.py - THE ALGORITHM ENGINE  (CPSC 335 Final Project)

This is the file you complete. Every project option (GridRestore, ShipSmart,
BloodLink) uses these SAME functions, so the app works as soon as they do.

    Part 1  build_index                      hash table + duplicate check
    Part 2  merge_sort, lower_bound          divide & conquer sort, binary search
    Part 3  MinHeap                          priority queue
    Part 4  greedy_select                    greedy algorithm
    Part 5  dp_select                        dynamic programming (0/1 knapsack)
    Part 6  bfs_reachable, dijkstra, mst_kruskal   graph algorithms
    Part 7  kmp_search                       string matching
    Part 8  tour_brute_force, tour_heuristic an NP-hard problem (TSP)

RULES (checked by check_project.py):
  * Write the algorithms yourself. Inside this file do NOT use:
    sorted(), .sort(), heapq, bisect, str.find(), str.index(), str.count(), re.
  * dict, set, list, collections.deque and itertools.permutations ARE allowed.
  * Do not change any function name or its inputs/outputs. The app and the
    tests depend on them.

Delete each `raise NotImplementedError(...)` line when you write that function.
Run  python check_project.py  to see which parts pass.
"""

from collections import deque
from itertools import permutations
import time


# =====================================================================
# PART 1 - Hash table lookup                              (Weeks 2, 11)
# =====================================================================
def build_index(records, key):
    """Index records by record[key] and find duplicate keys.

    records : list of dicts, e.g. [{"id": "A", ...}, {"id": "B", ...}]
    key     : the field to index by, e.g. "id"

    Return (index, duplicates)
      index      : dict  key value -> record   (keep the FIRST record seen)
      duplicates : list of key values seen more than once, in the order found

    Example: records with ids A, B, A  ->  ({"A": ..., "B": ...}, ["A"])
    Target: expected O(n) time.
    """
    index = {}
    duplicates = []
    seen_dups = set()

    for record in records:
        k = record[key] #loop through record
        if k not in index:
            index[k] = record #store record if its not alr in index k
        elif k not in seen_dups:
            seen_dups.add(k) #add k to dupe if its not in there yet
            duplicates.append(k)

    return index, duplicates
    # raise NotImplementedError("Part 1: build_index")


# =====================================================================
# PART 2 - Merge sort and binary search                        (Week 4)
# =====================================================================
def merge_sort(items, key=lambda x: x):
    """Return a NEW list with the items sorted by key(item), smallest first.

    Must be STABLE: items with equal keys keep their original order.
    Steps: 1) a list of 0 or 1 items is already sorted
           2) split in half and merge_sort each half (recursion)
           3) merge the two sorted halves: repeatedly take the smaller front item
              (when the keys are equal, take from the LEFT half -> stable)
    Target: O(n log n).
    """
    n = len(items)
    if n <= 1:
        return list(items)

    mid = n // 2 #split into 2 halves left and right 
    left = merge_sort(items[:mid], key) # recursively sort the left half
    right = merge_sort(items[mid:], key) # recursively sort the right half

    merged = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]): #pick from left
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    while i < len(left):
        merged.append(left[i])
        i += 1

    while j < len(right):
        merged.append(right[j])
        j += 1
    # append any leftover element from left and right after merging
    return merged
    # raise NotImplementedError("Part 2: merge_sort")


def lower_bound(sorted_items, target, key=lambda x: x):
    """Binary search on a list already sorted by key.

    Return the FIRST index i where key(sorted_items[i]) >= target.
    If every item is smaller than target, return len(sorted_items).

    Example: [1, 3, 3, 5, 9] with target 3 -> 1,  target 4 -> 3,  target 10 -> 5
    Target: O(log n).  Keep two pointers lo, hi and halve the range each step.
    """
    lo = 0
    hi = len(sorted_items)

    while lo < hi: #search range is between 0 and len(sorted_items)
        mid = (lo + hi) // 2
        if key(sorted_items[mid]) >= target:
            hi = mid #set hi = mid since it could be answer or an earlier index
        else:
            lo = mid + 1 #otherwise set lo = mid +1

    return lo #loop ends when lo = hi
    # raise NotImplementedError("Part 2: lower_bound")


# =====================================================================
# PART 3 - Priority queue (binary min-heap)                    (Week 11)
# =====================================================================
class MinHeap:
    """A binary min-heap of (priority, item) pairs stored in a Python list.

    The SMALLEST priority comes out first. Priorities may be numbers or tuples.
    When two priorities are equal, the item pushed FIRST comes out first.
    Hint: store entries as (priority, counter, item) and compare (priority, counter).

    For index i: parent = (i - 1) // 2, children = 2*i + 1 and 2*i + 2.
    """

    def __init__(self):
        self._a = []          # the heap array
        self._count = 0       # insertion counter for tie-breaking

    def __len__(self): #to check how many entries are there in the current list _a
        return len(self._a)

    def push(self, priority, item): 
        """Add an item. Append at the end, then 'bubble up'. O(log n)."""
        entry = (priority, self._count, item)
        self._count += 1     #increase count
        self._a.append(entry)   #append at the end of the list

        idx = len(self._a) - 1 #move index to the next last place 
        while idx > 0:
            parent = (idx - 1) // 2 #find the parent entry
            if self._a[idx][:2] < self._a[parent][:2]:  #check for priority to determine whether it should come first or after
                self._a[idx], self._a[parent] = self._a[parent], self._a[idx] #switch place between the parent and the index
                idx = parent
            else:
                break
        # raise NotImplementedError("Part 3: MinHeap.push")

    def peek(self):
        """Return (priority, item) with the smallest priority without removing it.
        Raise IndexError if the heap is empty. O(1)."""
        if not self._a:
            raise IndexError("peek from empty heap") #check to see if the list is empty
        top = self._a[0]
        return (top[0], top[2]) #return the root entry in the list
        # raise NotImplementedError("Part 3: MinHeap.peek")

    def pop(self):
        """Remove and return (priority, item) with the smallest priority.
        Move the last entry to the top, then 'bubble down'.
        Raise IndexError if the heap is empty. O(log n)."""
        if not self._a:
            raise IndexError("pop from empty heap") #empty list nothing to pop

        top = self._a[0]
        result = (top[0], top[2]) #save top priority result to return at the end
        last = self._a.pop() 

        if self._a:
            self._a[0] = last   
            idx = 0
            n = len(self._a) #check if theres any item left in the list
            while True: 
                left = 2 * idx + 1 #left half
                right = left + 1 #right half
                smallest = idx

                if left < n and self._a[left][:2] < self._a[smallest][:2]:  #if left child exists then set it to be smallest
                    smallest = left
                if right < n and self._a[right][:2] < self._a[smallest][:2]:  #if right child exists then set it to be smallest
                    smallest = right

                if smallest != idx: #still making sure if its the smallest or not 
                    self._a[idx], self._a[smallest] = self._a[smallest], self._a[idx]
                    idx = smallest
                else:
                    break
                    
        return result   
        # raise NotImplementedError("Part 3: MinHeap.pop")


# =====================================================================
# PART 4 - Greedy                                               (Week 5)
# =====================================================================
def greedy_select(items, capacity):
    """Greedy choice: best value per unit of weight first.

    items    : list of dicts {"id": ..., "weight": positive int, "value": number}
    capacity : int, the most total weight you may take

    1) order the items by value / weight, highest first (use YOUR merge_sort;
       equal ratios keep their original order)
    2) walk that order and take every item that still fits

    Return (chosen_ids, total_value, total_weight), chosen_ids in the order taken.
    Target: O(n log n).
    """
    # Initialize results
    chosen_ids = []
    total_value = 0
    total_weight = 0

    # Sort items by highest value-to-weight ratio
    ordered_items = merge_sort(
        items, key=lambda item: -(item["value"] / item["weight"])
    )

    # Go through each item in priority order
    for item in ordered_items:

        # Check if the item fits
        if total_weight + item["weight"] <= capacity:

            # Select the item and update totals
            chosen_ids.append(item["id"])
            total_value += item["value"]
            total_weight += item["weight"]

    return chosen_ids, total_value, total_weight


# =====================================================================
# PART 5 - Dynamic programming: 0/1 knapsack                (Weeks 6-7)
# =====================================================================
def dp_select(items, capacity):
    """Same input and output as greedy_select, but always the BEST total value.

    Table: best[i][c] = best value using only the first i items with capacity c
      best[0][c] = 0
      best[i][c] = best[i-1][c]                                  (skip item i)
                   or best[i-1][c - w] + v   if w <= c           (take item i)
    Then walk back from best[n][capacity] to find which items were taken.

    Return (chosen_ids, total_value, total_weight). chosen_ids in the same order
    as the items list. Target: O(n * capacity) time.
    """
    # Initialize results
    n = len(items)
    chosen_ids = []
    total_weight = 0

    # Create the DP table
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    # Go through each item
    for i in range(1, n + 1):
        item = items[i - 1]
        weight = item["weight"]
        value = item["value"]

        # Check every possible capacity
        for w in range(capacity + 1):

            # Skip the current item
            dp[i][w] = dp[i - 1][w]

            # Check if the item fits
            if weight <= w:

                # Calculate the value of taking the item
                take_value = value + dp[i - 1][w - weight]

                # Keep the better choice
                if take_value > dp[i][w]:
                    dp[i][w] = take_value

    # Find the maximum total value
    total_value = dp[n][capacity]

    # Backtrack to find the selected items
    remaining_capacity = capacity

    for i in range(n, 0, -1):

        # Check if the item was selected
        if dp[i][remaining_capacity] != dp[i - 1][remaining_capacity]:

            item = items[i - 1]

            chosen_ids.append(item["id"])
            total_weight += item["weight"]
            remaining_capacity -= item["weight"]

    # Restore original item order
    chosen_ids.reverse()

    return chosen_ids, total_value, total_weight


# =====================================================================
# PART 6 - Graphs                                           (Weeks 9-10)
# graph format: dict  node -> list of (neighbor, weight), undirected
# =====================================================================
def bfs_reachable(graph, start, blocked_edge=None):
    """Breadth-first search from start.

    blocked_edge : None, or a pair (u, v) that may NOT be used in either
                   direction (for example a broken line or a closed road).

    Return a dict  node -> number of hops from start  for every reachable node
    (start itself has 0). Use collections.deque as the queue. Target: O(V + E).
    """
    # Initialize reachable nodes and queue
    reachable = {start: 0}
    queue = deque([start])

    # Continue until the queue is empty
    while queue:
        current = queue.popleft()

        # Check each neighboring node
        for neighbor, weight in graph.get(current, []):

            # Skip the blocked edge in either direction
            if blocked_edge == (current, neighbor):
                continue

            if blocked_edge == (neighbor, current):
                continue

            # Visit unvisited neighbors
            if neighbor not in reachable:
                reachable[neighbor] = reachable[current] + 1
                queue.append(neighbor)

    return reachable


def dijkstra(graph, start):
    """Shortest paths from start (all weights >= 0). Use YOUR MinHeap.

    Return (dist, prev)
      dist[node] : length of the shortest path from start
      prev[node] : the node just before it on that path (prev[start] = None)
    Only reachable nodes appear in dist and prev. Target: O((V + E) log V).
    """
    # Initialize distances and previous nodes
    dist = {start: 0}
    prev = {start: None}

    # Initialize the priority queue
    heap = MinHeap()
    heap.push(0, start)

    # Continue until the heap is empty
    while len(heap) > 0:

        current_dist, current = heap.pop()

        # Skip outdated distances
        if current_dist > dist[current]:
            continue

        # Check each neighboring node
        for neighbor, weight in graph.get(current, []):

            new_dist = current_dist + weight

            # Check if a shorter path was found
            if neighbor not in dist or new_dist < dist[neighbor]:

                # Update the shortest path
                dist[neighbor] = new_dist
                prev[neighbor] = current

                # Add the updated node to the heap
                heap.push(new_dist, neighbor)

    return dist, prev


def path_to(prev, target):
    """GIVEN (do not change). Rebuild the path start -> target from prev."""
    if target not in prev:
        return []
    path = []
    while target is not None:
        path.append(target)
        target = prev[target]
    path.reverse()
    return path


def mst_kruskal(nodes, edges):
    """Minimum spanning tree with Kruskal's algorithm + union-find.

    nodes : list of node ids
    edges : list of (u, v, cost)

    Sort the edges by cost (YOUR merge_sort), then add each edge whose ends are
    in different components. Return (tree_edges, total_cost), tree_edges as
    (u, v, cost) in the order added. Target: O(E log E).
    """
    # Initialize results
    tree_edges = []
    total_cost = 0

    # Initialize union-find
    parent = {}
    rank = {}

    for node in nodes:
        parent[node] = node
        rank[node] = 0

    # Find the root of a component
    def find(node):
        if parent[node] != node:
            parent[node] = find(parent[node])

        return parent[node]

    # Combine two separate components
    def union(u, v):
        root_u = find(u)
        root_v = find(v)

        # Check if the nodes are already connected
        if root_u == root_v:
            return False

        # Combine components by rank
        if rank[root_u] < rank[root_v]:
            parent[root_u] = root_v

        elif rank[root_u] > rank[root_v]:
            parent[root_v] = root_u

        else:
            parent[root_v] = root_u
            rank[root_u] += 1

        return True

    # Sort edges by lowest cost
    ordered_edges = merge_sort(
        edges, key=lambda edge: edge[2]
    )

    # Go through each edge
    for u, v, cost in ordered_edges:

        # Select edges that do not create a cycle
        if union(u, v):
            tree_edges.append((u, v, cost))
            total_cost += cost

    return tree_edges, total_cost


# =====================================================================
# PART 7 - String matching                                     (Week 12)
# =====================================================================
def kmp_search(text, pattern):
    """Knuth-Morris-Pratt. Return a list of EVERY start index where pattern
    occurs in text, overlapping matches included. Empty pattern -> [].

    Example: kmp_search("aaaa", "aa") -> [0, 1, 2]
    1) build the failure table: fail[i] = length of the longest proper prefix of
       pattern[:i+1] that is also a suffix of it
    2) scan the text once, never moving backwards in the text
    Target: O(n + m).  Do not use str.find, str.index, `in` on strings, or re.
    """
    # Handle an empty pattern
    if len(pattern) == 0:
        return []

    # Initialize variables
    n = len(text)
    m = len(pattern)
    matches = []
    fail = [0] * m

    # Build the failure table
    length = 0
    i = 1

    while i < m:

        # Check for matching characters
        if pattern[i] == pattern[length]:
            length += 1
            fail[i] = length
            i += 1

        # Fall back to a shorter prefix
        elif length > 0:
            length = fail[length - 1]

        # No matching prefix
        else:
            fail[i] = 0
            i += 1

    # Initialize text and pattern positions
    i = 0
    j = 0

    # Search through the text
    while i < n:

        # Check for matching characters
        if text[i] == pattern[j]:
            i += 1
            j += 1

            # Record a complete match
            if j == m:
                matches.append(i - m)

                # Continue searching for overlapping matches
                j = fail[j - 1]

        # Use the failure table on a mismatch
        elif j > 0:
            j = fail[j - 1]

        # Move to the next character
        else:
            i += 1

    return matches


# =====================================================================
# PART 8 - An NP-hard problem: the shortest tour (TSP)          (Week 14)
# dist format: dist[a][b] = travel cost from place a to place b
# =====================================================================
def tour_cost(order, dist):
    """GIVEN (do not change). Cost of order[0] -> ... -> order[-1] -> order[0]."""
    return sum(dist[order[i]][order[(i + 1) % len(order)]] for i in range(len(order)))


def tour_brute_force(start, stops, dist):
    """EXACT answer: try every order of the stops (itertools.permutations).

    Each tour begins at start, visits every stop once, and returns to start.
    Return (order, cost) where order is a list beginning with start
    (do not repeat start at the end). If stops is empty return ([start], 0).
    Target: O(n!) - only for about 9 stops or fewer.
    """
    # Handle empty stops
    if not stops:
        return [start], 0

    # Initialize the best route
    best_order = []
    best_cost = float("inf")

    # Try every possible order of stops
    for stop_order in permutations(stops):

        # Add the starting location
        order = [start] + list(stop_order)

        # Calculate the total route cost
        cost = tour_cost(order, dist)

        # Keep the better route
        if cost < best_cost:
            best_cost = cost
            best_order = order

    return best_order, best_cost


def tour_heuristic(start, stops, dist):
    """FAST answer: nearest neighbor, then 2-opt improvement.

    1) nearest neighbor: from start, always go to the closest unvisited stop
    2) 2-opt: try reversing every segment order[i..j] (i >= 1, so start stays
       first); keep a reversal if it makes the tour shorter; repeat until no
       reversal helps
    Return (order, cost) in the same format as tour_brute_force.
    """
    # Handle empty stops
    if not stops:
        return [start], 0

    # Initialize the route
    order = [start]
    unvisited = list(stops)
    current = start

    # Build the route using nearest neighbor
    while unvisited:

        nearest = unvisited[0]

        # Find the closest unvisited stop
        for stop in unvisited:
            if dist[current][stop] < dist[current][nearest]:
                nearest = stop

        # Visit the nearest stop
        order.append(nearest)
        unvisited.remove(nearest)
        current = nearest

    # Calculate the initial route cost
    best_cost = tour_cost(order, dist)

    # Improve the route using 2-opt
    improved = True

    while improved:

        improved = False

        # Check every possible segment
        for i in range(1, len(order) - 1):
            for j in range(i + 1, len(order)):

                # Reverse the selected segment
                new_order = (
                    order[:i]
                    + order[i:j + 1][::-1]
                    + order[j + 1:]
                )

                # Calculate the new route cost
                new_cost = tour_cost(new_order, dist)

                # Keep the route if it is better
                if new_cost < best_cost:
                    order = new_order
                    best_cost = new_cost
                    improved = True

    return order, best_cost


# =====================================================================
# GIVEN - timing helper for the speed report               (Weeks 3, 13)
# =====================================================================
def time_it(func, *args, repeat=3):
    """GIVEN (do not change). Best wall-clock time in seconds over `repeat` runs."""
    best = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        func(*args)
        t = time.perf_counter() - t0
        best = t if best is None or t < best else best
    return best

# CPSC 335 Final Project Report

Export this file as a PDF named `Report_<Theme>_<LastName1>_<LastName2>.pdf` and submit it on Canvas.

## 1. Team and project
- Project option: ShipSmart 
- Phat Tran 
- Kevin Lam
- Arianna Washington 
- Our team selected ShipSmart because it allowed us to tackle real world engineering problems that build on managing constraints and route optimization. 

## 2. Links
- Live app (Streamlit Community Cloud): https://shipsmart-cpsc335-t2ueq393rwuhuvyhxkfhcw.streamlit.app/
- GitHub repository:https://github.com/ptran2005/shipsmart-cpsc335.git

## 3. Self-check result
<img width="562" height="287" alt="Screenshot 2026-12-05 at 10 47 58 PM" src="https://github.com/user-attachments/assets/1c0cc70b-1314-48f0-864e-ac30efdf9e35" />

## 4. Big-O table
| Part | Function | Time complexity | One sentence: why |
|---|---|---|---|
| 1 | build_index | O(n)| There was only one review of the records and the all of the inserts are O(1). |
| 2 | merge_sort | O (n log n) | Each level that merges cost approximately O(n) and is halved log n times. |
| 2 | lower_bound | O (log n) |  Each loop will halve between lo and hi. |
| 3 | MinHeap.push / pop | Both are O(log n) |  The tree height is log n. |
| 4 | greedy_select | O(n log n) | The scan to select items is only O(n). |
| 5 | dp_select | O(n*W) | The table has (n+1)x(W+1) cells and the backtrack adds only O(n). |
| 6 | bfs_reachable | O(V+E) | All the nodes are entered into the queue only once and every edge is checked n times. |
| 6 | dijkstra | O ((V+E)log V) | Each edge can result in one heap push or pop that will cost O(log V).|
| 6 | mst_kruskal | O(E log E) |  All the links sorted by cost and then following by two separate groups. |
| 7 | kmp_search | O(n+m) | the function spends time studying the pattern (m) and then reads the text from start to end (n)|
| 8 | tour_brute_force | O(n*n!) | Every possible order of visting is tried and then added to the entire route. |
| 8 | tour_heuristic | O(k*n^3) | The nearest stop is selected every time and with every stretch of the route the entire route is remeasured k times. |

## 5. Doubling test (Speed report tab)
Run the doubling test for TWO functions. For each, paste the table (or a screenshot) and answer:



Doubling Test 1: Merge_sort
Table: 

What ratio do you see when n doubles?
A. Around 2.0 on average amongst all four doublings. 2.2 was found at the larger and more reliable sizes. 

Does it match your Big-O? If not, why might that be?
A. It does match the O(n log n) given the doubling n should normally give a ratio of just over 2. 

Doubling Test 2: dp_select
Table: 

What ratio do you see when n doubles?
A. Here the average is 2.1 with the numbers of items being fixed at 40. 

Does it match your Big-O? If not, why might that be?
A. Given the number of items is fixed, O(n*W) does match with the results. Since W is linear, doubling W would give around double the time and that ratio would be just under 2.29. 

## 6. Greedy vs dynamic programming
Using your app, describe one setting where greedy loses to DP. Give the numbers from both, and explain in your own words why greedy's choice was worse.
The greedy solution loses points and  picks items with highest value per unit of weight first. It does not look back after it has made a decision. It chose a high ratio item and did not have enough capacity left for the next good item. The DP solution considers all combinations of items for all capacities. It therefore found a better combination of items for the given capacity.

## 7. The NP-hard part
- Up to how many stops does brute force finish in under 5 seconds on your laptop?
- In one example, how far was the heuristic from the exact answer?
- In 2-3 sentences: why can't we use brute force for 50 stops?
Brute force tries every order of the stops and that under a heuristic pathway is fast but not guranteed to be precise. 

## 8. Limitations
Two limitations of your app or of the simulated data.
Gueristic isn't a guaranteed option to optimize and the key words tend to be wrong due to spelling errors. 

## 9. Contributions
Each student writes 2-3 sentences on what they built and tested.

Phat Tran - I developed the core algorithms for ShipSmart. I implemented greedy and dynamic programming algorithms, and graph traversal. I helped with string-matching and shortest route.

Arianna Washington - I completed the final report, deployment and live demonstration. I was able to analyze the application and the functions of each role in the project as a whole. 

Kevin Lam - I built the basic index, merge sort, lower bound as well as minheap which is used for priority queue while merge sort and lower bound is divide and conquer short along with binary search

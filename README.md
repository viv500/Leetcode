# LeetCode & NeetCode Solutions

Accepted solutions to LeetCode and NeetCode problems, synced to this repo automatically as they're submitted. Everything is in Python.

## Repository layout

```
.
├── Leetcode/                        LeetCode submissions (synced by LeetSync)
│   └── <id>-<problem-slug>/
│       ├── <problem-slug>.py        latest accepted solution
│       ├── README.md                problem statement
│       └── Notes.md                 personal notes (some problems)
├── Data Structures & Algorithms/    NeetCode submissions (synced by NeetCode)
│   └── <problem-slug>/
│       └── submission-<n>.py        one file per accepted submission
├── scripts/generate_stats.py        builds the stats below from git history
├── stats/                           generated SVG charts (don't edit by hand)
└── .github/workflows/stats.yml      regenerates the stats on every push
```

### Where solutions come from

- **`Leetcode/`**: written by the [LeetSync](https://github.com/LeetSync/LeetSync) browser extension. Each accepted LeetCode submission is committed as `Time: … ms (…%) | Memory: … MB (…%) - LeetSync`, overwriting the solution file. Earlier versions stay in git history. The number before each folder name is LeetCode's internal question ID, which doesn't always match the problem number shown on the site.
- **`Data Structures & Algorithms/`**: written by NeetCode's GitHub sync, which always uses this folder name. Each accepted submission is a new `submission-<n>.py` file, committed as `Add: <slug> - submission-<n>`. NeetCode uses its own names for some problems (for example `two-integer-sum` is LeetCode's *Two Sum*).

### How the stats work

[`scripts/generate_stats.py`](scripts/generate_stats.py) reads the git log and counts every LeetSync and NeetCode submission commit as one accepted submission. NeetCode slugs are mapped to their LeetCode equivalents, so a problem solved on both sites counts once. Each problem gets a pattern from the NeetCode roadmap categories. Difficulty comes from the badge in each LeetCode problem's `README.md`.

A GitHub Action re-runs the script on every push, so the section below stays current. To run it locally:

```sh
python3 scripts/generate_stats.py
```

Problems the script can't assign to a pattern are counted as **Other**, and their slugs are printed when the script runs. Add them to the `P` mapping at the top of the script.

## Stats

<!-- STATS:START -->
| Unique problems | Accepted submissions | Active days | Longest streak | Best day | Median runtime |
|:-:|:-:|:-:|:-:|:-:|:-:|
| **325** | **1,126** | **154** | **27 days** | **40** submissions | beats **58%** |

Tracking since Aug 13, 2024. Longest streak: Apr 19, 2026 – May 15, 2026. 215 problems solved more than once; 112 solved on both LeetCode and NeetCode.

<img src="stats/activity.svg" alt="Monthly accepted submissions and cumulative unique problems" width="100%">

### Most practiced problems

| # | Problem | Pattern | Difficulty | Accepted submissions |
|--:|---|---|---|--:|
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Arrays & Hashing | Easy | 17 |
| 2 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Arrays & Hashing | Medium | 16 |
| 3 | [Clone Graph](https://leetcode.com/problems/clone-graph/) | Graphs | Medium | 12 |
| 4 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Arrays & Hashing | Medium | 12 |
| 5 | [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) | Trees | Medium | 12 |
| 6 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Graphs | Medium | 12 |
| 7 | [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | Graphs | Medium | 12 |
| 8 | [Insert Interval](https://leetcode.com/problems/insert-interval/) | Intervals | Medium | 11 |
| 9 | [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) | 1-D DP | Medium | 11 |
| 10 | [Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/) | Intervals | — | 11 |

### Busiest days

| Date | Accepted submissions |
|---|--:|
| Wednesday, May 6, 2026 | 40 |
| Saturday, Nov 22, 2025 | 31 |
| Sunday, Oct 18, 2026 | 29 |
| Sunday, Nov 22, 2026 | 29 |
| Wednesday, Apr 29, 2026 | 27 |

<details><summary>Problems solved on May 6, 2026 (23)</summary>

Word Ladder ×6, Target Sum ×4, Binary Tree Maximum Path Sum ×2, Coin Change II ×2, Construct Binary Tree from Preorder and Inorder Traversal ×2, Letter Combinations of a Phone Number ×2, Merge Triplets to Form Target Triplet ×2, Min Stack ×2, Permutation in String ×2, Subsets ×2, Subsets II ×2, Add Two Numbers, Diameter of Binary Tree, Find Median from Data Stream, Graph Valid Tree, Happy Number, Max Area of Island, Pacific Atlantic Water Flow, Set Matrix Zeroes, Valid Parenthesis String, Word Break, Word Search, Word Search II

</details>

### Problems by pattern

<img src="stats/patterns.svg" alt="Unique problems and accepted submissions per pattern" width="100%">

### Practice rhythm

Most active on **Wednesdays**; busiest hour is **2 pm** (107 submissions).

<img src="stats/weekday.svg" alt="Accepted submissions by day of week" width="49%"> <img src="stats/hours.svg" alt="Accepted submissions by hour of day" width="49%">

### Difficulty and performance

408 LeetCode submissions report a runtime percentile; 87 of them beat at least 90% of submissions.

<img src="stats/difficulty.svg" alt="Unique problems by difficulty" width="49%"> <img src="stats/runtime.svg" alt="LeetCode submissions by runtime percentile" width="49%">

<sub>Generated from git history by [`scripts/generate_stats.py`](scripts/generate_stats.py) · last submission Dec 13, 2026</sub>
<!-- STATS:END -->

#!/usr/bin/env python3
"""Generate the stats section of README.md and the SVG charts in stats/.

Reads only this repository's git history, so it needs no API keys or network.
Run from anywhere:  python3 scripts/generate_stats.py

What counts as a submission:
  * LeetCode: commits from LeetSync whose message starts with "Time: <n> ms".
  * NeetCode: commits whose message is "Add: <slug> - submission-<n>".
README / Notes commits and everything else are ignored.

To give a new problem a pattern, add its LeetCode slug to the right list in P
below. NeetCode slugs that differ from LeetCode's go in ALIAS. Anything
unmapped is counted under "Other".
"""
import collections
import datetime as dt
import html
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(ROOT, "README.md")
STATS_DIR = os.path.join(ROOT, "stats")
LEETCODE_DIR = "Leetcode"
NEETCODE_DIR = "Data Structures & Algorithms"
START, END = "<!-- STATS:START -->", "<!-- STATS:END -->"

# NeetCode slug -> LeetCode slug, so the same problem is counted once.
ALIAS = dict(l.split("=") for l in """anagram-groups=group-anagrams
binary-tree-diameter=diameter-of-binary-tree
binary-tree-from-preorder-and-inorder-traversal=construct-binary-tree-from-preorder-and-inorder-traversal
buy-and-sell-crypto=best-time-to-buy-and-sell-stock
buy-and-sell-crypto-with-cooldown=best-time-to-buy-and-sell-stock-with-cooldown
cheapest-flight-path=cheapest-flights-within-k-stops
combination-target-sum=combination-sum
combination-target-sum-ii=combination-sum-ii
combinations-of-a-phone-number=letter-combinations-of-a-phone-number
copy-linked-list-with-random-pointer=copy-list-with-random-pointer
count-connected-components=number-of-connected-components-in-an-undirected-graph
count-number-of-islands=number-of-islands
count-paths=unique-paths
count-squares=detect-squares
count-subsequences=distinct-subsequences
depth-of-binary-tree=maximum-depth-of-binary-tree
design-twitter-feed=design-twitter
design-word-search-data-structure=design-add-and-search-words-data-structure
duplicate-integer=contains-duplicate
eating-bananas=koko-eating-bananas
find-duplicate-integer=find-the-duplicate-number
find-median-in-a-data-stream=find-median-from-data-stream
find-target-in-rotated-sorted-array=search-in-rotated-sorted-array
foreign-dictionary=alien-dictionary
implement-prefix-tree=implement-trie-prefix-tree
insert-new-interval=insert-interval
invert-a-binary-tree=invert-binary-tree
is-anagram=valid-anagram
is-palindrome=valid-palindrome
islands-and-treasure=walls-and-gates
kth-largest-integer-in-a-stream=kth-largest-element-in-a-stream
kth-smallest-integer-in-bst=kth-smallest-element-in-a-bst
level-order-traversal-of-binary-tree=binary-tree-level-order-traversal
linked-list-cycle-detection=linked-list-cycle
longest-repeating-substring-with-replacement=longest-repeating-character-replacement
longest-substring-without-duplicates=longest-substring-without-repeating-characters
lowest-common-ancestor-in-binary-search-tree=lowest-common-ancestor-of-a-binary-search-tree
max-water-container=container-with-most-water
meeting-schedule=meeting-rooms
meeting-schedule-ii=meeting-rooms-ii
merge-k-sorted-linked-lists=merge-k-sorted-lists
merge-triplets-to-form-target=merge-triplets-to-form-target-triplet
merge-two-sorted-linked-lists=merge-two-sorted-lists
min-cost-to-connect-points=min-cost-to-connect-all-points
minimum-stack=min-stack
minimum-window-with-characters=minimum-window-substring
non-cyclical-number=happy-number
permutation-string=permutation-in-string
products-of-array-discluding-self=product-of-array-except-self
reconstruct-flight-path=reconstruct-itinerary
remove-node-from-end-of-linked-list=remove-nth-node-from-end-of-list
reorder-linked-list=reorder-list
reverse-a-linked-list=reverse-linked-list
rotate-matrix=rotate-image
rotting-fruit=rotting-oranges
same-binary-tree=same-tree
search-2d-matrix=search-a-2d-matrix
search-for-word=word-search
search-for-word-ii=word-search-ii
set-zeroes-in-matrix=set-matrix-zeroes
string-encode-and-decode=encode-and-decode-strings
task-scheduling=task-scheduler
three-integer-sum=3sum
top-k-elements-in-list=top-k-frequent-elements
two-integer-sum=two-sum
two-integer-sum-ii=two-sum-ii-input-array-is-sorted
valid-binary-search-tree=validate-binary-search-tree
valid-tree=graph-valid-tree
validate-parentheses=valid-parentheses
number-of-one-bits=number-of-1-bits""".split("\n"))


# Pattern -> LeetCode slugs (NeetCode roadmap categories plus extras).
P = {
"Arrays & Hashing": "two-sum contains-duplicate valid-anagram group-anagrams top-k-frequent-elements product-of-array-except-self valid-sudoku encode-and-decode-strings longest-consecutive-sequence majority-element sort-colors sort-an-array subarray-sum-equals-k subarray-sums-divisible-by-k contiguous-array insert-delete-getrandom-o1 range-sum-query-2d-immutable brick-wall longest-common-prefix single-number missing-number first-unique-character-in-a-string isomorphic-strings word-pattern unique-number-of-occurrences intersection-of-two-arrays-ii find-duplicate-file-in-system repeated-dna-sequences set-mismatch h-index destination-city shuffle-the-array count-the-number-of-consistent-strings duplicate-zeros check-if-every-row-and-column-contains-all-numbers check-if-a-string-is-an-acronym-of-words minimum-number-of-steps-to-make-two-strings-anagram unique-email-addresses mean-of-array-after-removing-some-elements partition-array-into-three-parts-with-equal-sum find-nearest-point-that-has-the-same-x-or-y-coordinate convert-1d-array-into-2d-array maximum-distance-in-arrays largest-number pascals-triangle rotate-array transpose-matrix count-number-of-nice-subarrays",
"Two Pointers": "valid-palindrome valid-palindrome-ii two-sum-ii-input-array-is-sorted 3sum container-with-most-water trapping-rain-water move-zeroes remove-duplicates-from-sorted-array merge-sorted-array reverse-string reverse-vowels-of-a-string is-subsequence merge-strings-alternately interval-list-intersections longest-word-in-dictionary-through-deleting reverse-words-in-a-string compare-version-numbers rearrange-spaces-between-words string-compression",
"Sliding Window": "best-time-to-buy-and-sell-stock longest-substring-without-repeating-characters longest-repeating-character-replacement permutation-in-string minimum-window-substring sliding-window-maximum minimum-size-subarray-sum max-consecutive-ones-iii maximum-erasure-value frequency-of-the-most-frequent-element find-all-anagrams-in-a-string maximum-average-subarray-i subarray-product-less-than-k fruit-into-baskets maximum-points-you-can-obtain-from-cards find-k-closest-elements",
"Stack": "valid-parentheses min-stack evaluate-reverse-polish-notation generate-parentheses daily-temperatures car-fleet largest-rectangle-in-histogram asteroid-collision decode-string simplify-path basic-calculator basic-calculator-ii online-stock-span next-greater-element-ii longest-valid-parentheses implement-queue-using-stacks maximum-nesting-depth-of-the-parentheses minimum-add-to-make-parentheses-valid minimum-remove-to-make-valid-parentheses",
"Binary Search": "binary-search search-a-2d-matrix koko-eating-bananas find-minimum-in-rotated-sorted-array search-in-rotated-sorted-array time-based-key-value-store median-of-two-sorted-arrays search-insert-position sqrtx first-bad-version guess-number-higher-or-lower valid-perfect-square capacity-to-ship-packages-within-d-days split-array-largest-sum random-pick-with-weight snapshot-array",
"Linked List": "reverse-linked-list merge-two-sorted-lists reorder-list remove-nth-node-from-end-of-list copy-list-with-random-pointer add-two-numbers linked-list-cycle find-the-duplicate-number lru-cache merge-k-sorted-lists reverse-nodes-in-k-group reverse-linked-list-ii palindrome-linked-list delete-node-in-a-linked-list odd-even-linked-list swap-nodes-in-pairs sort-list delete-the-middle-node-of-a-linked-list delete-nodes-from-linked-list-present-in-array remove-duplicates-from-sorted-list design-circular-queue",
"Trees": "invert-binary-tree maximum-depth-of-binary-tree diameter-of-binary-tree balanced-binary-tree same-tree subtree-of-a-binary-tree lowest-common-ancestor-of-a-binary-search-tree lowest-common-ancestor-of-a-binary-tree binary-tree-level-order-traversal binary-tree-right-side-view count-good-nodes-in-binary-tree validate-binary-search-tree kth-smallest-element-in-a-bst construct-binary-tree-from-preorder-and-inorder-traversal binary-tree-maximum-path-sum serialize-and-deserialize-binary-tree symmetric-tree binary-tree-zigzag-level-order-traversal vertical-order-traversal-of-a-binary-tree minimum-depth-of-binary-tree path-sum path-sum-ii path-sum-iii binary-tree-preorder-traversal binary-tree-postorder-traversal binary-tree-inorder-traversal binary-tree-paths distribute-coins-in-binary-tree delete-nodes-and-return-forest all-nodes-distance-k-in-binary-tree insert-into-a-binary-search-tree time-needed-to-inform-all-employees",
"Tries": "implement-trie-prefix-tree design-add-and-search-words-data-structure word-search-ii search-suggestions-system",
"Heap / Priority Queue": "kth-largest-element-in-a-stream last-stone-weight k-closest-points-to-origin kth-largest-element-in-an-array task-scheduler design-twitter find-median-from-data-stream single-threaded-cpu process-tasks-using-servers reorganize-string final-array-state-after-k-multiplication-operations-i car-pooling design-a-food-rating-system",
"Backtracking": "subsets combination-sum combination-sum-ii permutations subsets-ii word-search palindrome-partitioning letter-combinations-of-a-phone-number n-queens n-queens-ii combinations restore-ip-addresses",
"Graphs": "number-of-islands max-area-of-island clone-graph walls-and-gates rotting-oranges pacific-atlantic-water-flow surrounded-regions course-schedule course-schedule-ii graph-valid-tree number-of-connected-components-in-an-undirected-graph redundant-connection word-ladder number-of-enclaves number-of-closed-islands count-sub-islands as-far-from-land-as-possible shortest-path-in-binary-matrix 01-matrix flood-fill number-of-provinces open-the-lock is-graph-bipartite all-paths-from-source-to-target shortest-bridge accounts-merge evaluate-division minimum-height-trees satisfiability-of-equality-equations number-of-operations-to-make-network-connected shortest-path-in-a-grid-with-obstacles-elimination parallel-courses-iii",
"Advanced Graphs": "network-delay-time reconstruct-itinerary min-cost-to-connect-all-points swim-in-rising-water alien-dictionary cheapest-flights-within-k-stops path-with-minimum-effort minimum-obstacle-removal-to-reach-corner find-the-safest-path-in-a-grid",
"1-D DP": "climbing-stairs min-cost-climbing-stairs house-robber house-robber-ii house-robber-iii longest-palindromic-substring palindromic-substrings decode-ways coin-change maximum-product-subarray word-break word-break-ii longest-increasing-subsequence partition-equal-subset-sum fibonacci-number n-th-tribonacci-number perfect-squares delete-and-earn longest-string-chain best-team-with-no-conflicts maximum-subarray counting-bits",
"2-D DP": "unique-paths unique-paths-ii longest-common-subsequence best-time-to-buy-and-sell-stock-with-cooldown coin-change-ii target-sum interleaving-string longest-increasing-path-in-matrix distinct-subsequences edit-distance burst-balloons regular-expression-matching wildcard-matching uncrossed-lines minimum-path-sum stone-game minimum-difficulty-of-a-job-schedule",
"Greedy": "jump-game jump-game-ii gas-station hand-of-straights merge-triplets-to-form-target-triplet partition-labels valid-parenthesis-string candy lemonade-change best-time-to-buy-and-sell-stock-ii most-profit-assigning-work maximum-product-of-three-numbers",
"Intervals": "insert-interval merge-intervals non-overlapping-intervals meeting-rooms meeting-rooms-ii minimum-interval-including-query my-calendar-i",
"Math & Geometry": "rotate-image spiral-matrix set-matrix-zeroes happy-number plus-one pow-x-n multiply-strings detect-squares game-of-life power-of-two power-of-four palindrome-number reverse-integer string-to-integer-atoi count-and-say fizz-buzz excel-sheet-column-title walking-robot-simulation calculate-money-in-leetcode-bank to-lower-case password-strength student-attendance-record-i check-if-one-string-swap-can-make-strings-equal simple-bank-system",
"Bit Manipulation": "number-of-1-bits reverse-bits sum-of-two-integers",
}
PAT = {s: k for k, v in P.items() for s in v.split()}

PATTERN_ORDER = list(P)

# ---------------------------------------------------------------- data

LC_FOLDER = re.compile(r"^(?:" + re.escape(LEETCODE_DIR) + r"/)?(\d+)-([^/]+)/[^/]+$")
RUNTIME = re.compile(r"Time: (\d+) ms \(([\d.]+)%\) \| Memory: ([\d.]+) MB \(([\d.]+)%\)")
NEET = re.compile(r"^Add: (.+) - submission-(\d+)")


def canon(slug):
    return ALIAS.get(slug, slug)


def read_problem_meta():
    """Title and difficulty from LeetSync README.md files (new and old location)."""
    title, diff = {}, {}
    for base in (os.path.join(ROOT, LEETCODE_DIR), ROOT):
        if not os.path.isdir(base):
            continue
        for d in os.listdir(base):
            m = re.match(r"^\d+-(.+)$", d)
            readme = os.path.join(base, d, "README.md")
            if not m or not os.path.isfile(readme):
                continue
            with open(readme, encoding="utf-8", errors="ignore") as f:
                head = f.read(1000)
            t = re.search(r'problems/[^"]+">([^<]+)</a>', head)
            k = re.search(r"Difficulty-([A-Za-z]+)", head)
            title.setdefault(m.group(1), html.unescape(t.group(1)) if t else None)
            diff.setdefault(m.group(1), k.group(1) if k else None)
    return title, diff


def read_submissions():
    out = subprocess.run(
        ["git", "-c", "core.quotepath=off", "log", "--format=@@%H|%aI|%s", "--name-only"],
        cwd=ROOT, check=True, capture_output=True, text=True,
    ).stdout
    subs = []
    for block in out.split("@@")[1:]:
        lines = [l for l in block.strip().split("\n") if l.strip()]
        _, date, msg = lines[0].split("|", 2)
        files = lines[1:]
        t = dt.datetime.fromisoformat(date)
        if msg.startswith("Time:"):
            for f in files:
                m = LC_FOLDER.match(f)
                if m and not f.endswith(".md"):
                    r = RUNTIME.search(msg)
                    subs.append(dict(t=t, src="LeetCode", slug=canon(m.group(2)),
                                     rt=float(r.group(2)) if r else None))
                    break
        else:
            m = NEET.match(msg)
            if m:
                subs.append(dict(t=t, src="NeetCode", slug=canon(m.group(1)), rt=None))
    subs.sort(key=lambda s: s["t"])
    return subs


# ---------------------------------------------------------------- svg

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
STYLE = f"""<style>
text{{font-family:{FONT};fill:#59636e;font-size:12px}}
.t{{font-size:15px;font-weight:600;fill:#1f2328}}
.v{{fill:#1f2328;font-weight:600}}
.bg{{fill:#ffffff;stroke:#d1d9e0}}
.grid{{stroke:#d1d9e0}}
.c0{{fill:#0969da}}.c0s{{stroke:#0969da}}.c0l{{fill:#0969da;opacity:.25}}
.c1{{fill:#bf8700}}.c1s{{stroke:#bf8700;fill:none}}
.easy{{fill:#1a7f37}}.medium{{fill:#bf8700}}.hard{{fill:#cf222e}}
.w{{fill:#ffffff;font-weight:600}}
@media (prefers-color-scheme:dark){{
text{{fill:#9198a1}}.t,.v{{fill:#f0f6fc}}.bg{{fill:#0d1117;stroke:#3d444d}}.grid{{stroke:#3d444d}}
.c0{{fill:#4493f8}}.c0s{{stroke:#4493f8}}.c0l{{fill:#4493f8;opacity:.3}}
.c1{{fill:#d29922}}.c1s{{stroke:#d29922}}
.easy{{fill:#3fb950}}.medium{{fill:#d29922}}.hard{{fill:#f85149}}.w{{fill:#0d1117}}}}
</style>"""


def esc(s):
    return html.escape(str(s), quote=True)


def svg(w, h, title, body, desc):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{esc(desc)}"><title>{esc(desc)}</title>{STYLE}'
            f'<rect class="bg" x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="8"/>'
            f'<text class="t" x="20" y="30">{esc(title)}</text>{body}</svg>\n')


def hbar_chart(title, rows, w=820, label_w=170, desc=""):
    """rows: (label, value, secondary_value_or_None, value_text)"""
    top, rh = 50, 24
    h = top + rh * len(rows) + 16
    mx = max((max(r[1], r[2] or 0) for r in rows), default=1) or 1
    x0, x1 = 20 + label_w, w - 190
    body = []
    for i, (lab, v, v2, txt) in enumerate(rows):
        y = top + i * rh
        body.append(f'<text x="{x0-10}" y="{y+13}" text-anchor="end">{esc(lab)}</text>')
        if v2:
            body.append(f'<rect class="c0l" x="{x0}" y="{y+2}" width="{(x1-x0)*v2/mx:.1f}" height="15" rx="3"/>')
        body.append(f'<rect class="c0" x="{x0}" y="{y+2}" width="{max(2,(x1-x0)*v/mx):.1f}" height="15" rx="3"/>')
        body.append(f'<text class="v" x="{x0 + (x1-x0)*max(v, v2 or 0)/mx + 8:.1f}" y="{y+14}">{esc(txt)}</text>')
    return svg(w, h, title, "".join(body), desc or title)


def col_chart(title, rows, w=400, h=220, every=1, highlight=None, desc=""):
    """rows: (label, value)"""
    top, bottom, l, r = 50, 30, 20, 20
    n = len(rows)
    mx = max((v for _, v in rows), default=1) or 1
    step = (w - l - r) / n
    bw = step * 0.72
    body = [f'<line class="grid" x1="{l}" x2="{w-r}" y1="{h-bottom}" y2="{h-bottom}"/>']
    for i, (lab, v) in enumerate(rows):
        bh = (h - top - bottom - 14) * v / mx
        x = l + i * step + (step - bw) / 2
        cls = "c1" if highlight and highlight(lab, v) else "c0"
        body.append(f'<rect class="{cls}" x="{x:.1f}" y="{h-bottom-bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="2"><title>{esc(lab)}: {v}</title></rect>')
        if n <= 12:
            body.append(f'<text x="{x+bw/2:.1f}" y="{h-bottom-bh-4:.1f}" text-anchor="middle" font-size="10">{v}</text>')
        if i % every == 0:
            body.append(f'<text x="{x+bw/2:.1f}" y="{h-bottom+16}" text-anchor="middle">{esc(lab)}</text>')
    return svg(w, h, title, "".join(body), desc or title)


def nice_max(v, ticks=4):
    """Smallest 'round' number >= v that splits evenly into `ticks` steps."""
    if v <= 0:
        return ticks
    raw = v / ticks
    mag = 10 ** (len(str(int(raw))) - 1)
    for m in (1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10):
        if m * mag >= raw:
            return int(m * mag * ticks)


def activity_chart(months, w=820, h=280):
    top, bottom, l, r = 60, 34, 46, 54
    n = len(months)
    mx = nice_max(max(m["subs"] for m in months))
    cmx = nice_max(max(m["cum"] for m in months))
    step = (w - l - r) / n
    bw = step * 0.7
    ph = h - top - bottom
    body = []
    for k in range(5):  # gridlines + left axis
        yv = mx * k / 4
        y = h - bottom - ph * k / 4
        body.append(f'<line class="grid" x1="{l}" x2="{w-r}" y1="{y:.1f}" y2="{y:.1f}"/>')
        body.append(f'<text x="{l-8}" y="{y+4:.1f}" text-anchor="end">{round(yv)}</text>')
        body.append(f'<text x="{w-r+8}" y="{y+4:.1f}">{round(cmx*k/4)}</text>')
    pts = []
    every = max(1, round(n / 10))
    for i, m in enumerate(months):
        x = l + i * step + (step - bw) / 2
        bh = ph * m["subs"] / mx
        body.append(f'<rect class="c0" x="{x:.1f}" y="{h-bottom-bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="2"><title>{m["label"]}: {m["subs"]} submissions, {m["cum"]} unique problems to date</title></rect>')
        pts.append(f'{x+bw/2:.1f},{h-bottom-ph*m["cum"]/cmx:.1f}')
        if i % every == 0:
            body.append(f'<text x="{x+bw/2:.1f}" y="{h-bottom+18}" text-anchor="middle">{m["short"]}</text>')
    body.append(f'<polyline class="c1s" stroke-width="2.5" points="{" ".join(pts)}"/>')
    body.append(f'<rect class="c0" x="20" y="40" width="10" height="10" rx="2"/><text x="36" y="49">Accepted submissions per month (left axis)</text>')
    body.append(f'<rect class="c1" x="330" y="40" width="10" height="10" rx="2"/><text x="346" y="49">Unique problems solved to date (right axis)</text>')
    return svg(w, h, "Activity over time", "".join(body), "Monthly accepted submissions and cumulative unique problems")


def difficulty_chart(counts, w=400, h=150):
    tot = sum(counts.values()) or 1
    x, l, r = 20, 20, 20
    body = []
    for d in ("Easy", "Medium", "Hard"):
        bw = (w - l - r) * counts.get(d, 0) / tot
        if bw > 0:
            body.append(f'<rect class="{d.lower()}" x="{x:.1f}" y="52" width="{bw:.1f}" height="30"/>')
            if bw > 34:
                body.append(f'<text class="w" x="{x+bw/2:.1f}" y="72" text-anchor="middle">{round(100*counts[d]/tot)}%</text>')
        x += bw
    lx = 20
    for d in ("Easy", "Medium", "Hard"):
        body.append(f'<rect class="{d.lower()}" x="{lx}" y="104" width="10" height="10" rx="2"/><text x="{lx+16}" y="113">{d} <tspan class="v">{counts.get(d,0)}</tspan></text>')
        lx += 120
    body.append(f'<text x="20" y="136" font-size="11">Problems with a LeetCode difficulty badge</text>')
    return svg(w, h, "Difficulty mix", "".join(body), "Unique problems by difficulty")


# ---------------------------------------------------------------- stats


def build():
    titles, diffs = read_problem_meta()
    subs = read_submissions()
    if not subs:
        raise SystemExit("No submissions found in git history.")

    def name(slug):
        if titles.get(slug):
            return titles[slug]
        small = {"a", "an", "and", "at", "by", "for", "from", "in", "of", "on", "or", "the", "to", "with"}
        words = []
        for i, w in enumerate(slug.split("-")):
            if w in ("ii", "iii", "iv", "bst", "lru", "o1"):
                words.append(w.upper())
            else:
                words.append(w if i and w in small else w.capitalize())
        return " ".join(words).replace("3sum", "3Sum")

    probs = collections.Counter(s["slug"] for s in subs)
    days = collections.Counter(s["t"].date() for s in subs)
    ds = sorted(days)
    best = cur = 1
    s_start = s_end = c_start = ds[0]
    for a, b in zip(ds, ds[1:]):
        if (b - a).days == 1:
            cur += 1
        else:
            cur, c_start = 1, b
        if cur > best:
            best, s_start, s_end = cur, c_start, b

    rts = sorted(s["rt"] for s in subs if s["rt"] is not None)
    median_rt = rts[len(rts) // 2] if rts else None
    pat = lambda slug: PAT.get(slug, "Other")

    # monthly
    mon = collections.Counter(s["t"].strftime("%Y-%m") for s in subs)
    months, seen, i = [], set(), 0
    y, m = subs[0]["t"].year, subs[0]["t"].month
    end = (subs[-1]["t"].year, subs[-1]["t"].month)
    while (y, m) <= end:
        key = f"{y:04d}-{m:02d}"
        while i < len(subs) and subs[i]["t"].strftime("%Y-%m") <= key:
            seen.add(subs[i]["slug"]); i += 1
        d0 = dt.date(y, m, 1)
        months.append(dict(subs=mon[key], cum=len(seen), label=d0.strftime("%b %Y"), short=d0.strftime("%b '%y")))
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)

    os.makedirs(STATS_DIR, exist_ok=True)

    def write(fname, content):
        with open(os.path.join(STATS_DIR, fname), "w", encoding="utf-8") as f:
            f.write(content)

    write("activity.svg", activity_chart(months))

    pp = collections.Counter(pat(p) for p in probs)
    ps = collections.Counter(pat(s["slug"]) for s in subs)
    order = sorted(pp, key=lambda k: (-pp[k], -ps[k]))
    write("patterns.svg", hbar_chart(
        "Problems by pattern",
        [(k, pp[k], ps[k], f"{pp[k]} problems · {ps[k]} subs") for k in order],
        desc="Unique problems per pattern (dark bar) and accepted submissions (light bar)"))

    wd = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    wc = collections.Counter(s["t"].strftime("%a") for s in subs)
    write("weekday.svg", col_chart("By day of week", [(d, wc[d]) for d in wd],
                                   highlight=lambda lab, v: lab in ("Sat", "Sun"),
                                   desc="Accepted submissions by day of week"))
    hc = collections.Counter(s["t"].hour for s in subs)
    hl = lambda h: "12a" if h == 0 else f"{h}a" if h < 12 else "12p" if h == 12 else f"{h-12}p"
    write("hours.svg", col_chart("By hour of day", [(hl(h), hc[h]) for h in range(24)], every=3,
                                 desc="Accepted submissions by hour of day (committer's local time)"))
    dcount = collections.Counter(diffs[p] for p in probs if diffs.get(p))
    write("difficulty.svg", difficulty_chart(dcount))
    buckets = [(f"{lo}%+" if lo == 90 else f"{lo}%", sum(1 for v in rts if lo <= v < lo + 10 or (lo == 90 and v >= 100))) for lo in range(0, 100, 10)]
    write("runtime.svg", col_chart("Runtime percentile (beats %)", buckets, highlight=lambda lab, v: lab == "90%+",
                                   desc="LeetCode submissions by runtime percentile bucket"))

    # ---- markdown
    fmt_d = lambda d: f"{d:%b} {d.day}, {d.year}"
    top10 = sorted(probs.items(), key=lambda kv: (-kv[1], name(kv[0])))[:10]
    top_days = sorted(days.items(), key=lambda kv: (-kv[1], kv[0]))[:5]
    bd, bn = top_days[0]
    bd_probs = collections.Counter(s["slug"] for s in subs if s["t"].date() == bd)
    busiest_wd = max(wd, key=lambda d: wc[d])
    full_wd = dict(zip(wd, ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]))
    hl12 = lambda h: f"{h % 12 or 12} {'am' if h < 12 else 'pm'}"
    busiest_h = max(range(24), key=lambda h: hc[h])
    multi = sum(1 for n in probs.values() if n > 1)
    both = sum(1 for p in probs if {s["src"] for s in subs if s["slug"] == p} == {"LeetCode", "NeetCode"})

    L = []
    L.append(f"| Unique problems | Accepted submissions | Active days | Longest streak | Best day | Median runtime |")
    L.append("|:-:|:-:|:-:|:-:|:-:|:-:|")
    L.append(f"| **{len(probs):,}** | **{len(subs):,}** | **{len(days):,}** | **{best} days** | **{bn}** submissions | beats **{median_rt:.0f}%** |" if median_rt is not None else
             f"| **{len(probs):,}** | **{len(subs):,}** | **{len(days):,}** | **{best} days** | **{bn}** submissions | n/a |")
    L.append("")
    L.append(f"Tracking since {fmt_d(subs[0]['t'].date())}. Longest streak: {fmt_d(s_start)} – {fmt_d(s_end)}. "
             f"{multi} problems solved more than once; {both} solved on both LeetCode and NeetCode.")
    L.append("")
    L.append('<img src="stats/activity.svg" alt="Monthly accepted submissions and cumulative unique problems" width="100%">')
    L.append("")
    L.append("### Most practiced problems")
    L.append("")
    L.append("| # | Problem | Pattern | Difficulty | Accepted submissions |")
    L.append("|--:|---|---|---|--:|")
    for i, (p, n) in enumerate(top10, 1):
        L.append(f"| {i} | [{name(p)}](https://leetcode.com/problems/{p}/) | {pat(p)} | {diffs.get(p) or '—'} | {n} |")
    L.append("")
    L.append("### Busiest days")
    L.append("")
    L.append("| Date | Accepted submissions |")
    L.append("|---|--:|")
    for d, n in top_days:
        L.append(f"| {d:%A}, {fmt_d(d)} | {n} |")
    L.append("")
    L.append(f"<details><summary>Problems solved on {fmt_d(bd)} ({len(bd_probs)})</summary>\n")
    L.append(", ".join(f"{name(p)}" + (f" ×{n}" if n > 1 else "") for p, n in sorted(bd_probs.items(), key=lambda kv: (-kv[1], name(kv[0])))))
    L.append("\n</details>")
    L.append("")
    L.append("### Problems by pattern")
    L.append("")
    L.append('<img src="stats/patterns.svg" alt="Unique problems and accepted submissions per pattern" width="100%">')
    L.append("")
    L.append("### Practice rhythm")
    L.append("")
    L.append(f"Most active on **{full_wd[busiest_wd]}s**; busiest hour is **{hl12(busiest_h)}** ({hc[busiest_h]} submissions).")
    L.append("")
    L.append('<img src="stats/weekday.svg" alt="Accepted submissions by day of week" width="49%"> '
             '<img src="stats/hours.svg" alt="Accepted submissions by hour of day" width="49%">')
    L.append("")
    L.append("### Difficulty and performance")
    L.append("")
    L.append(f"{len(rts)} LeetCode submissions report a runtime percentile; "
             f"{sum(1 for v in rts if v >= 90)} of them beat at least 90% of submissions.")
    L.append("")
    L.append('<img src="stats/difficulty.svg" alt="Unique problems by difficulty" width="49%"> '
             '<img src="stats/runtime.svg" alt="LeetCode submissions by runtime percentile" width="49%">')
    L.append("")
    L.append(f"<sub>Generated from git history by [`scripts/generate_stats.py`](scripts/generate_stats.py) · "
             f"last submission {fmt_d(subs[-1]['t'].date())}</sub>")
    section = "\n".join(L)

    with open(README, encoding="utf-8") as f:
        text = f.read()
    if START not in text or END not in text:
        raise SystemExit(f"README.md needs {START} and {END} markers.")
    before, rest = text.split(START, 1)
    _, after = rest.split(END, 1)
    new = f"{before}{START}\n{section}\n{END}{after}"
    if new != text:
        with open(README, "w", encoding="utf-8") as f:
            f.write(new)
    unmapped = sorted(p for p in probs if p not in PAT)
    if unmapped:
        print("No pattern for:", ", ".join(unmapped))
    print(f"{len(subs)} submissions, {len(probs)} problems")


if __name__ == "__main__":
    build()

# LeetCode · Learn the pattern

**171 problems across 54 topics** · [Practice pairs](#practice-pairs) · [Try a debugging challenge](#debugging-challenge) · [Full topic index](#leetcode-topics) · [Contribute](#contribute)

I’m Aarnav Arya. I started this repository to keep track of my interview practice. Now I use it to answer a harder question after each solve. **If one constraint changed, would I know which part of my solution to change?**

Pick a pair below. Solve the first problem, read the second, and predict what changes before opening the code.

## Practice pairs

| Start here | Then try | What changes? |
| --- | --- | --- |
| [Subsets](./0078-subsets) | [Permutations](./0046-permutations) | A subset can skip earlier elements forever. What goes wrong if a permutation does that? |
| [Max Area of Island](./0695-max-area-of-island) | [Rotting Oranges](./0994-rotting-oranges) | Counting connected cells becomes tracking time. How do you model several starting points moving at once? |
| [Course Schedule](./0207-course-schedule) | [Course Schedule II](./0210-course-schedule-ii) | Once you know a schedule exists, when should you record each course to produce a valid order? |

<details>
<summary>Check your reasoning after trying both problems</summary>

- **Backtracking.** Subsets use increasing indices so each selection appears once. Permutations can choose any unused index at each step. Otherwise, choosing 2 first in `[1, 2]` would rule out `[2, 1]`.
- **Grid traversal.** A depth-first search can count an island in any visit order. For the oranges, start a breadth-first search with every rotten orange in the queue. Process one full layer per minute.
- **Prerequisites.** These solutions follow edges from a course to its prerequisites. Append each course after visiting all its prerequisites. A course encountered again on the active path signals a cycle.

</details>

## Debugging challenge

In [my Rotting Oranges solution](./0994-rotting-oranges/0994-rotting-oranges.py), I left a comment about mixing up `and` and `or`. Try catching the bug yourself.

Suppose the grid is `[[2, 0, 1]]`. The rotten orange on the left cannot reach the fresh one across the empty cell. The expected result is `-1`.

**Why could the following Python check let the rot jump across the gap?** Assume the first neighbor checked is one column to the left.

```python
# Deliberately broken
if 0 <= nr < rows or 0 <= nc < cols or grid[nr][nc] == 1:
    grid[nr][nc] = 2
```

<details>
<summary>Hint 1 · Trace the coordinates</summary>

From row 0, column 0, a step left takes you to `(0, -1)`. Which part of the condition already evaluates to true?

</details>

<details>
<summary>Hint 2 · Think about Python indexing</summary>

What does `grid[0][-1]` refer to in a row with three cells?

</details>

<details>
<summary>Reveal the fix and a second test</summary>

The row is valid, so `or` short-circuits immediately. Python then writes to column `-1`, which is the last cell. A positive out-of-range index could also raise an `IndexError`.

```python
if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
    grid[nr][nc] = 2
```

Both bounds must hold before the lookup. Only a fresh orange can enter the queue, and marking it immediately prevents another neighbor from adding it twice.

**Next test.** For `[[2, 1, 1, 1, 2]]`, the answer is **2 minutes**. Both ends spread simultaneously. Processing each cell at most once takes O(rows × cols) time and O(rows × cols) worst-case queue space.

</details>

## Six-month roadmap

| Period | Target | How to check progress |
| --- | --- | --- |
| Months 1–2 | Publish 10 paired lessons | Each includes a prediction question, progressive hints and a worked example. |
| Months 3–4 | Add automated checks for the first 20 solutions | Run example cases and edge cases on pull requests. Keep a regression test for each documented bug. |
| Months 5–6 | Reach 25 pairs covering 50 problems | Publish a topic map and a reusable lesson template so contributors can add the next pair. |

## Contribute

A useful first contribution is a **small input that exposes a common mistake**. [Open an issue](https://github.com/AARNAV-ARYA/LEETCODE/issues/new) with the problem number, input, expected result and the reasoning that leads to the wrong answer. For a pull request, include a hint that helps someone discover the fix independently.

The topic index below is maintained with [LeetHub v2](https://github.com/arunbhardwaj/LeetHub-2.0). A problem can appear under several topics.

<!---LeetCode Topics Start-->
# LeetCode Topics
## Array
|  |
| ------- |
| [0016-3sum-closest](./0016-3sum-closest) |
| [0039-combination-sum](./0039-combination-sum) |
| [0046-permutations](./0046-permutations) |
| [0078-subsets](./0078-subsets) |
| [0088-merge-sorted-array](./0088-merge-sorted-array) |
| [0105-construct-binary-tree-from-preorder-and-inorder-traversal](./0105-construct-binary-tree-from-preorder-and-inorder-traversal) |
| [0106-construct-binary-tree-from-inorder-and-postorder-traversal](./0106-construct-binary-tree-from-inorder-and-postorder-traversal) |
| [0108-convert-sorted-array-to-binary-search-tree](./0108-convert-sorted-array-to-binary-search-tree) |
| [0118-pascals-triangle](./0118-pascals-triangle) |
| [0119-pascals-triangle-ii](./0119-pascals-triangle-ii) |
| [0130-surrounded-regions](./0130-surrounded-regions) |
| [0137-single-number-ii](./0137-single-number-ii) |
| [0169-majority-element](./0169-majority-element) |
| [0209-minimum-size-subarray-sum](./0209-minimum-size-subarray-sum) |
| [0229-majority-element-ii](./0229-majority-element-ii) |
| [0287-find-the-duplicate-number](./0287-find-the-duplicate-number) |
| [0303-range-sum-query-immutable](./0303-range-sum-query-immutable) |
| [0347-top-k-frequent-elements](./0347-top-k-frequent-elements) |
| [0378-kth-smallest-element-in-a-sorted-matrix](./0378-kth-smallest-element-in-a-sorted-matrix) |
| [0417-pacific-atlantic-water-flow](./0417-pacific-atlantic-water-flow) |
| [0442-find-all-duplicates-in-an-array](./0442-find-all-duplicates-in-an-array) |
| [0463-island-perimeter](./0463-island-perimeter) |
| [0494-target-sum](./0494-target-sum) |
| [0532-k-diff-pairs-in-an-array](./0532-k-diff-pairs-in-an-array) |
| [0561-array-partition](./0561-array-partition) |
| [0594-longest-harmonious-subsequence](./0594-longest-harmonious-subsequence) |
| [0605-can-place-flowers](./0605-can-place-flowers) |
| [0628-maximum-product-of-three-numbers](./0628-maximum-product-of-three-numbers) |
| [0674-longest-continuous-increasing-subsequence](./0674-longest-continuous-increasing-subsequence) |
| [0692-top-k-frequent-words](./0692-top-k-frequent-words) |
| [0695-max-area-of-island](./0695-max-area-of-island) |
| [0713-subarray-product-less-than-k](./0713-subarray-product-less-than-k) |
| [0724-find-pivot-index](./0724-find-pivot-index) |
| [0733-flood-fill](./0733-flood-fill) |
| [0744-find-smallest-letter-greater-than-target](./0744-find-smallest-letter-greater-than-target) |
| [0889-construct-binary-tree-from-preorder-and-postorder-traversal](./0889-construct-binary-tree-from-preorder-and-postorder-traversal) |
| [0896-monotonic-array](./0896-monotonic-array) |
| [0905-sort-array-by-parity](./0905-sort-array-by-parity) |
| [0953-verifying-an-alien-dictionary](./0953-verifying-an-alien-dictionary) |
| [0973-k-closest-points-to-origin](./0973-k-closest-points-to-origin) |
| [0994-rotting-oranges](./0994-rotting-oranges) |
| [1046-last-stone-weight](./1046-last-stone-weight) |
| [1051-height-checker](./1051-height-checker) |
| [1207-unique-number-of-occurrences](./1207-unique-number-of-occurrences) |
| [1260-shift-2d-grid](./1260-shift-2d-grid) |
| [1288-remove-covered-intervals](./1288-remove-covered-intervals) |
| [1331-rank-transform-of-an-array](./1331-rank-transform-of-an-array) |
| [1337-the-k-weakest-rows-in-a-matrix](./1337-the-k-weakest-rows-in-a-matrix) |
| [1356-sort-integers-by-the-number-of-1-bits](./1356-sort-integers-by-the-number-of-1-bits) |
| [1403-minimum-subsequence-in-non-increasing-order](./1403-minimum-subsequence-in-non-increasing-order) |
| [1636-sort-array-by-increasing-frequency](./1636-sort-array-by-increasing-frequency) |
| [1732-find-the-highest-altitude](./1732-find-the-highest-altitude) |
| [1752-check-if-array-is-sorted-and-rotated](./1752-check-if-array-is-sorted-and-rotated) |
| [1863-sum-of-all-subset-xor-totals](./1863-sum-of-all-subset-xor-totals) |
| [1967-number-of-strings-that-appear-as-substrings-in-word](./1967-number-of-strings-that-appear-as-substrings-in-word) |
| [1979-find-greatest-common-divisor-of-array](./1979-find-greatest-common-divisor-of-array) |
| [2091-removing-minimum-and-maximum-from-array](./2091-removing-minimum-and-maximum-from-array) |
| [2108-find-first-palindromic-string-in-the-array](./2108-find-first-palindromic-string-in-the-array) |
| [2293-min-max-game](./2293-min-max-game) |
| [2535-difference-between-element-sum-and-digit-sum-of-an-array](./2535-difference-between-element-sum-and-digit-sum-of-an-array) |
| [2574-left-and-right-sum-differences](./2574-left-and-right-sum-differences) |
| [2778-sum-of-squares-of-special-elements](./2778-sum-of-squares-of-special-elements) |
| [2897-apply-operations-on-array-to-maximize-sum-of-squares](./2897-apply-operations-on-array-to-maximize-sum-of-squares) |
| [2913-subarrays-distinct-element-sum-of-squares-i](./2913-subarrays-distinct-element-sum-of-squares-i) |
| [2974-minimum-number-game](./2974-minimum-number-game) |
| [3105-longest-strictly-increasing-or-strictly-decreasing-subarray](./3105-longest-strictly-increasing-or-strictly-decreasing-subarray) |
| [3312-sorted-gcd-pair-queries](./3312-sorted-gcd-pair-queries) |
| [3397-maximum-number-of-distinct-elements-after-operations](./3397-maximum-number-of-distinct-elements-after-operations) |
| [3471-find-the-largest-almost-missing-integer](./3471-find-the-largest-almost-missing-integer) |
| [3513-number-of-unique-xor-triplets-i](./3513-number-of-unique-xor-triplets-i) |
| [3550-smallest-index-with-digit-sum-equal-to-index](./3550-smallest-index-with-digit-sum-equal-to-index) |
| [3718-smallest-missing-multiple-of-k](./3718-smallest-missing-multiple-of-k) |
| [3727-maximum-alternating-sum-of-squares](./3727-maximum-alternating-sum-of-squares) |
| [3866-first-unique-even-element](./3866-first-unique-even-element) |
| [3867-sum-of-gcd-of-formed-pairs](./3867-sum-of-gcd-of-formed-pairs) |
| [3875-construct-uniform-parity-array-i](./3875-construct-uniform-parity-array-i) |
| [3903-smallest-stable-index-i](./3903-smallest-stable-index-i) |
| [3925-concatenate-array-with-reverse](./3925-concatenate-array-with-reverse) |
## Prefix Sum
|  |
| ------- |
| [0209-minimum-size-subarray-sum](./0209-minimum-size-subarray-sum) |
| [0303-range-sum-query-immutable](./0303-range-sum-query-immutable) |
| [0713-subarray-product-less-than-k](./0713-subarray-product-less-than-k) |
| [0724-find-pivot-index](./0724-find-pivot-index) |
| [1732-find-the-highest-altitude](./1732-find-the-highest-altitude) |
| [2574-left-and-right-sum-differences](./2574-left-and-right-sum-differences) |
| [3312-sorted-gcd-pair-queries](./3312-sorted-gcd-pair-queries) |
| [3903-smallest-stable-index-i](./3903-smallest-stable-index-i) |
## Greedy
|  |
| ------- |
| [0316-remove-duplicate-letters](./0316-remove-duplicate-letters) |
| [0561-array-partition](./0561-array-partition) |
| [0605-can-place-flowers](./0605-can-place-flowers) |
| [1403-minimum-subsequence-in-non-increasing-order](./1403-minimum-subsequence-in-non-increasing-order) |
| [2091-removing-minimum-and-maximum-from-array](./2091-removing-minimum-and-maximum-from-array) |
| [2600-k-items-with-the-maximum-sum](./2600-k-items-with-the-maximum-sum) |
| [2897-apply-operations-on-array-to-maximize-sum-of-squares](./2897-apply-operations-on-array-to-maximize-sum-of-squares) |
| [3014-minimum-number-of-pushes-to-type-word-i](./3014-minimum-number-of-pushes-to-type-word-i) |
| [3016-minimum-number-of-pushes-to-type-word-ii](./3016-minimum-number-of-pushes-to-type-word-ii) |
| [3397-maximum-number-of-distinct-elements-after-operations](./3397-maximum-number-of-distinct-elements-after-operations) |
| [3723-maximize-sum-of-squares-of-digits](./3723-maximize-sum-of-squares-of-digits) |
| [3727-maximum-alternating-sum-of-squares](./3727-maximum-alternating-sum-of-squares) |
## Sorting
|  |
| ------- |
| [0016-3sum-closest](./0016-3sum-closest) |
| [0088-merge-sorted-array](./0088-merge-sorted-array) |
| [0169-majority-element](./0169-majority-element) |
| [0229-majority-element-ii](./0229-majority-element-ii) |
| [0347-top-k-frequent-elements](./0347-top-k-frequent-elements) |
| [0378-kth-smallest-element-in-a-sorted-matrix](./0378-kth-smallest-element-in-a-sorted-matrix) |
| [0389-find-the-difference](./0389-find-the-difference) |
| [0442-find-all-duplicates-in-an-array](./0442-find-all-duplicates-in-an-array) |
| [0532-k-diff-pairs-in-an-array](./0532-k-diff-pairs-in-an-array) |
| [0561-array-partition](./0561-array-partition) |
| [0594-longest-harmonious-subsequence](./0594-longest-harmonious-subsequence) |
| [0628-maximum-product-of-three-numbers](./0628-maximum-product-of-three-numbers) |
| [0692-top-k-frequent-words](./0692-top-k-frequent-words) |
| [0905-sort-array-by-parity](./0905-sort-array-by-parity) |
| [0973-k-closest-points-to-origin](./0973-k-closest-points-to-origin) |
| [0987-vertical-order-traversal-of-a-binary-tree](./0987-vertical-order-traversal-of-a-binary-tree) |
| [1051-height-checker](./1051-height-checker) |
| [1288-remove-covered-intervals](./1288-remove-covered-intervals) |
| [1331-rank-transform-of-an-array](./1331-rank-transform-of-an-array) |
| [1337-the-k-weakest-rows-in-a-matrix](./1337-the-k-weakest-rows-in-a-matrix) |
| [1356-sort-integers-by-the-number-of-1-bits](./1356-sort-integers-by-the-number-of-1-bits) |
| [1403-minimum-subsequence-in-non-increasing-order](./1403-minimum-subsequence-in-non-increasing-order) |
| [1636-sort-array-by-increasing-frequency](./1636-sort-array-by-increasing-frequency) |
| [2974-minimum-number-game](./2974-minimum-number-game) |
| [3016-minimum-number-of-pushes-to-type-word-ii](./3016-minimum-number-of-pushes-to-type-word-ii) |
| [3397-maximum-number-of-distinct-elements-after-operations](./3397-maximum-number-of-distinct-elements-after-operations) |
| [3536-maximum-product-of-two-digits](./3536-maximum-product-of-two-digits) |
| [3727-maximum-alternating-sum-of-squares](./3727-maximum-alternating-sum-of-squares) |
| [3867-sum-of-gcd-of-formed-pairs](./3867-sum-of-gcd-of-formed-pairs) |
## Two Pointers
|  |
| ------- |
| [0016-3sum-closest](./0016-3sum-closest) |
| [0061-rotate-list](./0061-rotate-list) |
| [0088-merge-sorted-array](./0088-merge-sorted-array) |
| [0141-linked-list-cycle](./0141-linked-list-cycle) |
| [0142-linked-list-cycle-ii](./0142-linked-list-cycle-ii) |
| [0160-intersection-of-two-linked-lists](./0160-intersection-of-two-linked-lists) |
| [0287-find-the-duplicate-number](./0287-find-the-duplicate-number) |
| [0344-reverse-string](./0344-reverse-string) |
| [0345-reverse-vowels-of-a-string](./0345-reverse-vowels-of-a-string) |
| [0392-is-subsequence](./0392-is-subsequence) |
| [0532-k-diff-pairs-in-an-array](./0532-k-diff-pairs-in-an-array) |
| [0541-reverse-string-ii](./0541-reverse-string-ii) |
| [0557-reverse-words-in-a-string-iii](./0557-reverse-words-in-a-string-iii) |
| [0905-sort-array-by-parity](./0905-sort-array-by-parity) |
| [0917-reverse-only-letters](./0917-reverse-only-letters) |
| [2000-reverse-prefix-of-word](./2000-reverse-prefix-of-word) |
| [2108-find-first-palindromic-string-in-the-array](./2108-find-first-palindromic-string-in-the-array) |
| [3750-minimum-number-of-flips-to-reverse-binary-string](./3750-minimum-number-of-flips-to-reverse-binary-string) |
| [3794-reverse-string-prefix](./3794-reverse-string-prefix) |
| [3867-sum-of-gcd-of-formed-pairs](./3867-sum-of-gcd-of-formed-pairs) |
| [3884-first-matching-character-from-both-ends](./3884-first-matching-character-from-both-ends) |
## String
|  |
| ------- |
| [0003-longest-substring-without-repeating-characters](./0003-longest-substring-without-repeating-characters) |
| [0058-length-of-last-word](./0058-length-of-last-word) |
| [0127-word-ladder](./0127-word-ladder) |
| [0257-binary-tree-paths](./0257-binary-tree-paths) |
| [0316-remove-duplicate-letters](./0316-remove-duplicate-letters) |
| [0344-reverse-string](./0344-reverse-string) |
| [0345-reverse-vowels-of-a-string](./0345-reverse-vowels-of-a-string) |
| [0383-ransom-note](./0383-ransom-note) |
| [0387-first-unique-character-in-a-string](./0387-first-unique-character-in-a-string) |
| [0389-find-the-difference](./0389-find-the-difference) |
| [0392-is-subsequence](./0392-is-subsequence) |
| [0412-fizz-buzz](./0412-fizz-buzz) |
| [0415-add-strings](./0415-add-strings) |
| [0521-longest-uncommon-subsequence-i](./0521-longest-uncommon-subsequence-i) |
| [0541-reverse-string-ii](./0541-reverse-string-ii) |
| [0557-reverse-words-in-a-string-iii](./0557-reverse-words-in-a-string-iii) |
| [0692-top-k-frequent-words](./0692-top-k-frequent-words) |
| [0917-reverse-only-letters](./0917-reverse-only-letters) |
| [0953-verifying-an-alien-dictionary](./0953-verifying-an-alien-dictionary) |
| [1021-remove-outermost-parentheses](./1021-remove-outermost-parentheses) |
| [1461-check-if-a-string-contains-all-binary-codes-of-size-k](./1461-check-if-a-string-contains-all-binary-codes-of-size-k) |
| [1556-thousand-separator](./1556-thousand-separator) |
| [1967-number-of-strings-that-appear-as-substrings-in-word](./1967-number-of-strings-that-appear-as-substrings-in-word) |
| [2000-reverse-prefix-of-word](./2000-reverse-prefix-of-word) |
| [2108-find-first-palindromic-string-in-the-array](./2108-find-first-palindromic-string-in-the-array) |
| [2124-check-if-all-as-appears-before-all-bs](./2124-check-if-all-as-appears-before-all-bs) |
| [2269-find-the-k-beauty-of-a-number](./2269-find-the-k-beauty-of-a-number) |
| [2351-first-letter-to-appear-twice](./2351-first-letter-to-appear-twice) |
| [2409-count-days-spent-together](./2409-count-days-spent-together) |
| [2810-faulty-keyboard](./2810-faulty-keyboard) |
| [3014-minimum-number-of-pushes-to-type-word-i](./3014-minimum-number-of-pushes-to-type-word-i) |
| [3016-minimum-number-of-pushes-to-type-word-ii](./3016-minimum-number-of-pushes-to-type-word-ii) |
| [3083-existence-of-a-substring-in-a-string-and-its-reverse](./3083-existence-of-a-substring-in-a-string-and-its-reverse) |
| [3498-reverse-degree-of-a-string](./3498-reverse-degree-of-a-string) |
| [3499-maximize-active-section-with-trade-i](./3499-maximize-active-section-with-trade-i) |
| [3750-minimum-number-of-flips-to-reverse-binary-string](./3750-minimum-number-of-flips-to-reverse-binary-string) |
| [3794-reverse-string-prefix](./3794-reverse-string-prefix) |
| [3884-first-matching-character-from-both-ends](./3884-first-matching-character-from-both-ends) |
| [3894-traffic-signal-color](./3894-traffic-signal-color) |
| [3931-check-adjacent-digit-differences](./3931-check-adjacent-digit-differences) |
## Dynamic Programming
|  |
| ------- |
| [0070-climbing-stairs](./0070-climbing-stairs) |
| [0118-pascals-triangle](./0118-pascals-triangle) |
| [0119-pascals-triangle-ii](./0119-pascals-triangle-ii) |
| [0264-ugly-number-ii](./0264-ugly-number-ii) |
| [0392-is-subsequence](./0392-is-subsequence) |
| [0494-target-sum](./0494-target-sum) |
## Backtracking
|  |
| ------- |
| [0039-combination-sum](./0039-combination-sum) |
| [0046-permutations](./0046-permutations) |
| [0077-combinations](./0077-combinations) |
| [0078-subsets](./0078-subsets) |
| [0089-gray-code](./0089-gray-code) |
| [0113-path-sum-ii](./0113-path-sum-ii) |
| [0257-binary-tree-paths](./0257-binary-tree-paths) |
| [0494-target-sum](./0494-target-sum) |
| [1863-sum-of-all-subset-xor-totals](./1863-sum-of-all-subset-xor-totals) |
## Binary Search
|  |
| ------- |
| [0209-minimum-size-subarray-sum](./0209-minimum-size-subarray-sum) |
| [0278-first-bad-version](./0278-first-bad-version) |
| [0287-find-the-duplicate-number](./0287-find-the-duplicate-number) |
| [0374-guess-number-higher-or-lower](./0374-guess-number-higher-or-lower) |
| [0378-kth-smallest-element-in-a-sorted-matrix](./0378-kth-smallest-element-in-a-sorted-matrix) |
| [0532-k-diff-pairs-in-an-array](./0532-k-diff-pairs-in-an-array) |
| [0713-subarray-product-less-than-k](./0713-subarray-product-less-than-k) |
| [0744-find-smallest-letter-greater-than-target](./0744-find-smallest-letter-greater-than-target) |
| [1337-the-k-weakest-rows-in-a-matrix](./1337-the-k-weakest-rows-in-a-matrix) |
| [3312-sorted-gcd-pair-queries](./3312-sorted-gcd-pair-queries) |
## Sliding Window
|  |
| ------- |
| [0003-longest-substring-without-repeating-characters](./0003-longest-substring-without-repeating-characters) |
| [0209-minimum-size-subarray-sum](./0209-minimum-size-subarray-sum) |
| [0594-longest-harmonious-subsequence](./0594-longest-harmonious-subsequence) |
| [0713-subarray-product-less-than-k](./0713-subarray-product-less-than-k) |
| [2269-find-the-k-beauty-of-a-number](./2269-find-the-k-beauty-of-a-number) |
## Hash Table
|  |
| ------- |
| [0003-longest-substring-without-repeating-characters](./0003-longest-substring-without-repeating-characters) |
| [0105-construct-binary-tree-from-preorder-and-inorder-traversal](./0105-construct-binary-tree-from-preorder-and-inorder-traversal) |
| [0106-construct-binary-tree-from-inorder-and-postorder-traversal](./0106-construct-binary-tree-from-inorder-and-postorder-traversal) |
| [0127-word-ladder](./0127-word-ladder) |
| [0133-clone-graph](./0133-clone-graph) |
| [0141-linked-list-cycle](./0141-linked-list-cycle) |
| [0142-linked-list-cycle-ii](./0142-linked-list-cycle-ii) |
| [0160-intersection-of-two-linked-lists](./0160-intersection-of-two-linked-lists) |
| [0169-majority-element](./0169-majority-element) |
| [0229-majority-element-ii](./0229-majority-element-ii) |
| [0264-ugly-number-ii](./0264-ugly-number-ii) |
| [0347-top-k-frequent-elements](./0347-top-k-frequent-elements) |
| [0383-ransom-note](./0383-ransom-note) |
| [0387-first-unique-character-in-a-string](./0387-first-unique-character-in-a-string) |
| [0389-find-the-difference](./0389-find-the-difference) |
| [0442-find-all-duplicates-in-an-array](./0442-find-all-duplicates-in-an-array) |
| [0532-k-diff-pairs-in-an-array](./0532-k-diff-pairs-in-an-array) |
| [0594-longest-harmonious-subsequence](./0594-longest-harmonious-subsequence) |
| [0692-top-k-frequent-words](./0692-top-k-frequent-words) |
| [0889-construct-binary-tree-from-preorder-and-postorder-traversal](./0889-construct-binary-tree-from-preorder-and-postorder-traversal) |
| [0953-verifying-an-alien-dictionary](./0953-verifying-an-alien-dictionary) |
| [0987-vertical-order-traversal-of-a-binary-tree](./0987-vertical-order-traversal-of-a-binary-tree) |
| [1207-unique-number-of-occurrences](./1207-unique-number-of-occurrences) |
| [1331-rank-transform-of-an-array](./1331-rank-transform-of-an-array) |
| [1461-check-if-a-string-contains-all-binary-codes-of-size-k](./1461-check-if-a-string-contains-all-binary-codes-of-size-k) |
| [1636-sort-array-by-increasing-frequency](./1636-sort-array-by-increasing-frequency) |
| [2351-first-letter-to-appear-twice](./2351-first-letter-to-appear-twice) |
| [2897-apply-operations-on-array-to-maximize-sum-of-squares](./2897-apply-operations-on-array-to-maximize-sum-of-squares) |
| [2913-subarrays-distinct-element-sum-of-squares-i](./2913-subarrays-distinct-element-sum-of-squares-i) |
| [3016-minimum-number-of-pushes-to-type-word-ii](./3016-minimum-number-of-pushes-to-type-word-ii) |
| [3083-existence-of-a-substring-in-a-string-and-its-reverse](./3083-existence-of-a-substring-in-a-string-and-its-reverse) |
| [3312-sorted-gcd-pair-queries](./3312-sorted-gcd-pair-queries) |
| [3471-find-the-largest-almost-missing-integer](./3471-find-the-largest-almost-missing-integer) |
| [3718-smallest-missing-multiple-of-k](./3718-smallest-missing-multiple-of-k) |
| [3866-first-unique-even-element](./3866-first-unique-even-element) |
| [3945-digit-frequency-score](./3945-digit-frequency-score) |
## Bit Manipulation
|  |
| ------- |
| [0078-subsets](./0078-subsets) |
| [0089-gray-code](./0089-gray-code) |
| [0137-single-number-ii](./0137-single-number-ii) |
| [0190-reverse-bits](./0190-reverse-bits) |
| [0287-find-the-duplicate-number](./0287-find-the-duplicate-number) |
| [0389-find-the-difference](./0389-find-the-difference) |
| [1356-sort-integers-by-the-number-of-1-bits](./1356-sort-integers-by-the-number-of-1-bits) |
| [1461-check-if-a-string-contains-all-binary-codes-of-size-k](./1461-check-if-a-string-contains-all-binary-codes-of-size-k) |
| [1863-sum-of-all-subset-xor-totals](./1863-sum-of-all-subset-xor-totals) |
| [2351-first-letter-to-appear-twice](./2351-first-letter-to-appear-twice) |
| [2897-apply-operations-on-array-to-maximize-sum-of-squares](./2897-apply-operations-on-array-to-maximize-sum-of-squares) |
| [3513-number-of-unique-xor-triplets-i](./3513-number-of-unique-xor-triplets-i) |
| [3750-minimum-number-of-flips-to-reverse-binary-string](./3750-minimum-number-of-flips-to-reverse-binary-string) |
## Counting
|  |
| ------- |
| [0169-majority-element](./0169-majority-element) |
| [0229-majority-element-ii](./0229-majority-element-ii) |
| [0347-top-k-frequent-elements](./0347-top-k-frequent-elements) |
| [0383-ransom-note](./0383-ransom-note) |
| [0387-first-unique-character-in-a-string](./0387-first-unique-character-in-a-string) |
| [0594-longest-harmonious-subsequence](./0594-longest-harmonious-subsequence) |
| [0692-top-k-frequent-words](./0692-top-k-frequent-words) |
| [1356-sort-integers-by-the-number-of-1-bits](./1356-sort-integers-by-the-number-of-1-bits) |
| [2351-first-letter-to-appear-twice](./2351-first-letter-to-appear-twice) |
| [3016-minimum-number-of-pushes-to-type-word-ii](./3016-minimum-number-of-pushes-to-type-word-ii) |
| [3312-sorted-gcd-pair-queries](./3312-sorted-gcd-pair-queries) |
| [3866-first-unique-even-element](./3866-first-unique-even-element) |
## Divide and Conquer
|  |
| ------- |
| [0023-merge-k-sorted-lists](./0023-merge-k-sorted-lists) |
| [0105-construct-binary-tree-from-preorder-and-inorder-traversal](./0105-construct-binary-tree-from-preorder-and-inorder-traversal) |
| [0106-construct-binary-tree-from-inorder-and-postorder-traversal](./0106-construct-binary-tree-from-inorder-and-postorder-traversal) |
| [0108-convert-sorted-array-to-binary-search-tree](./0108-convert-sorted-array-to-binary-search-tree) |
| [0169-majority-element](./0169-majority-element) |
| [0190-reverse-bits](./0190-reverse-bits) |
| [0347-top-k-frequent-elements](./0347-top-k-frequent-elements) |
| [0889-construct-binary-tree-from-preorder-and-postorder-traversal](./0889-construct-binary-tree-from-preorder-and-postorder-traversal) |
| [0973-k-closest-points-to-origin](./0973-k-closest-points-to-origin) |
## Linked List
|  |
| ------- |
| [0023-merge-k-sorted-lists](./0023-merge-k-sorted-lists) |
| [0025-reverse-nodes-in-k-group](./0025-reverse-nodes-in-k-group) |
| [0061-rotate-list](./0061-rotate-list) |
| [0083-remove-duplicates-from-sorted-list](./0083-remove-duplicates-from-sorted-list) |
| [0114-flatten-binary-tree-to-linked-list](./0114-flatten-binary-tree-to-linked-list) |
| [0141-linked-list-cycle](./0141-linked-list-cycle) |
| [0142-linked-list-cycle-ii](./0142-linked-list-cycle-ii) |
| [0160-intersection-of-two-linked-lists](./0160-intersection-of-two-linked-lists) |
| [0203-remove-linked-list-elements](./0203-remove-linked-list-elements) |
| [0206-reverse-linked-list](./0206-reverse-linked-list) |
## Recursion
|  |
| ------- |
| [0025-reverse-nodes-in-k-group](./0025-reverse-nodes-in-k-group) |
| [0203-remove-linked-list-elements](./0203-remove-linked-list-elements) |
| [0206-reverse-linked-list](./0206-reverse-linked-list) |
## Math
|  |
| ------- |
| [0070-climbing-stairs](./0070-climbing-stairs) |
| [0089-gray-code](./0089-gray-code) |
| [0258-add-digits](./0258-add-digits) |
| [0263-ugly-number](./0263-ugly-number) |
| [0264-ugly-number-ii](./0264-ugly-number-ii) |
| [0412-fizz-buzz](./0412-fizz-buzz) |
| [0415-add-strings](./0415-add-strings) |
| [0628-maximum-product-of-three-numbers](./0628-maximum-product-of-three-numbers) |
| [0973-k-closest-points-to-origin](./0973-k-closest-points-to-origin) |
| [1863-sum-of-all-subset-xor-totals](./1863-sum-of-all-subset-xor-totals) |
| [1979-find-greatest-common-divisor-of-array](./1979-find-greatest-common-divisor-of-array) |
| [2269-find-the-k-beauty-of-a-number](./2269-find-the-k-beauty-of-a-number) |
| [2409-count-days-spent-together](./2409-count-days-spent-together) |
| [2535-difference-between-element-sum-and-digit-sum-of-an-array](./2535-difference-between-element-sum-and-digit-sum-of-an-array) |
| [2600-k-items-with-the-maximum-sum](./2600-k-items-with-the-maximum-sum) |
| [3014-minimum-number-of-pushes-to-type-word-i](./3014-minimum-number-of-pushes-to-type-word-i) |
| [3312-sorted-gcd-pair-queries](./3312-sorted-gcd-pair-queries) |
| [3513-number-of-unique-xor-triplets-i](./3513-number-of-unique-xor-triplets-i) |
| [3536-maximum-product-of-two-digits](./3536-maximum-product-of-two-digits) |
| [3550-smallest-index-with-digit-sum-equal-to-index](./3550-smallest-index-with-digit-sum-equal-to-index) |
| [3723-maximize-sum-of-squares-of-digits](./3723-maximize-sum-of-squares-of-digits) |
| [3750-minimum-number-of-flips-to-reverse-binary-string](./3750-minimum-number-of-flips-to-reverse-binary-string) |
| [3867-sum-of-gcd-of-formed-pairs](./3867-sum-of-gcd-of-formed-pairs) |
| [3870-count-commas-in-range](./3870-count-commas-in-range) |
| [3875-construct-uniform-parity-array-i](./3875-construct-uniform-parity-array-i) |
| [3894-traffic-signal-color](./3894-traffic-signal-color) |
| [3945-digit-frequency-score](./3945-digit-frequency-score) |
## Rolling Hash
|  |
| ------- |
| [1461-check-if-a-string-contains-all-binary-codes-of-size-k](./1461-check-if-a-string-contains-all-binary-codes-of-size-k) |
## Hash Function
|  |
| ------- |
| [1461-check-if-a-string-contains-all-binary-codes-of-size-k](./1461-check-if-a-string-contains-all-binary-codes-of-size-k) |
## Interactive
|  |
| ------- |
| [0278-first-bad-version](./0278-first-bad-version) |
| [0374-guess-number-higher-or-lower](./0374-guess-number-higher-or-lower) |
## Simulation
|  |
| ------- |
| [0258-add-digits](./0258-add-digits) |
| [0412-fizz-buzz](./0412-fizz-buzz) |
| [0415-add-strings](./0415-add-strings) |
| [1260-shift-2d-grid](./1260-shift-2d-grid) |
| [2293-min-max-game](./2293-min-max-game) |
| [2810-faulty-keyboard](./2810-faulty-keyboard) |
| [2974-minimum-number-game](./2974-minimum-number-game) |
| [3498-reverse-degree-of-a-string](./3498-reverse-degree-of-a-string) |
| [3867-sum-of-gcd-of-formed-pairs](./3867-sum-of-gcd-of-formed-pairs) |
| [3894-traffic-signal-color](./3894-traffic-signal-color) |
| [3925-concatenate-array-with-reverse](./3925-concatenate-array-with-reverse) |
## Stack
|  |
| ------- |
| [0094-binary-tree-inorder-traversal](./0094-binary-tree-inorder-traversal) |
| [0114-flatten-binary-tree-to-linked-list](./0114-flatten-binary-tree-to-linked-list) |
| [0316-remove-duplicate-letters](./0316-remove-duplicate-letters) |
| [1021-remove-outermost-parentheses](./1021-remove-outermost-parentheses) |
| [2000-reverse-prefix-of-word](./2000-reverse-prefix-of-word) |
## Queue
|  |
| ------- |
| [0387-first-unique-character-in-a-string](./0387-first-unique-character-in-a-string) |
## Heap (Priority Queue)
|  |
| ------- |
| [0023-merge-k-sorted-lists](./0023-merge-k-sorted-lists) |
| [0264-ugly-number-ii](./0264-ugly-number-ii) |
| [0347-top-k-frequent-elements](./0347-top-k-frequent-elements) |
| [0378-kth-smallest-element-in-a-sorted-matrix](./0378-kth-smallest-element-in-a-sorted-matrix) |
| [0692-top-k-frequent-words](./0692-top-k-frequent-words) |
| [0973-k-closest-points-to-origin](./0973-k-closest-points-to-origin) |
| [1046-last-stone-weight](./1046-last-stone-weight) |
| [1337-the-k-weakest-rows-in-a-matrix](./1337-the-k-weakest-rows-in-a-matrix) |
| [2974-minimum-number-game](./2974-minimum-number-game) |
## Matrix
|  |
| ------- |
| [0130-surrounded-regions](./0130-surrounded-regions) |
| [0378-kth-smallest-element-in-a-sorted-matrix](./0378-kth-smallest-element-in-a-sorted-matrix) |
| [0417-pacific-atlantic-water-flow](./0417-pacific-atlantic-water-flow) |
| [0463-island-perimeter](./0463-island-perimeter) |
| [0695-max-area-of-island](./0695-max-area-of-island) |
| [0733-flood-fill](./0733-flood-fill) |
| [0994-rotting-oranges](./0994-rotting-oranges) |
| [1260-shift-2d-grid](./1260-shift-2d-grid) |
| [1337-the-k-weakest-rows-in-a-matrix](./1337-the-k-weakest-rows-in-a-matrix) |
## Combinatorics
|  |
| ------- |
| [1863-sum-of-all-subset-xor-totals](./1863-sum-of-all-subset-xor-totals) |
| [3312-sorted-gcd-pair-queries](./3312-sorted-gcd-pair-queries) |
## Enumeration
|  |
| ------- |
| [1863-sum-of-all-subset-xor-totals](./1863-sum-of-all-subset-xor-totals) |
| [2778-sum-of-squares-of-special-elements](./2778-sum-of-squares-of-special-elements) |
| [3499-maximize-active-section-with-trade-i](./3499-maximize-active-section-with-trade-i) |
## Number Theory
|  |
| ------- |
| [0258-add-digits](./0258-add-digits) |
| [1979-find-greatest-common-divisor-of-array](./1979-find-greatest-common-divisor-of-array) |
| [3312-sorted-gcd-pair-queries](./3312-sorted-gcd-pair-queries) |
| [3867-sum-of-gcd-of-formed-pairs](./3867-sum-of-gcd-of-formed-pairs) |
## Monotonic Stack
|  |
| ------- |
| [0316-remove-duplicate-letters](./0316-remove-duplicate-letters) |
## Database
|  |
| ------- |
| [1757-recyclable-and-low-fat-products](./1757-recyclable-and-low-fat-products) |
## Memoization
|  |
| ------- |
| [0070-climbing-stairs](./0070-climbing-stairs) |
## Tree
|  |
| ------- |
| [0094-binary-tree-inorder-traversal](./0094-binary-tree-inorder-traversal) |
| [0098-validate-binary-search-tree](./0098-validate-binary-search-tree) |
| [0100-same-tree](./0100-same-tree) |
| [0101-symmetric-tree](./0101-symmetric-tree) |
| [0102-binary-tree-level-order-traversal](./0102-binary-tree-level-order-traversal) |
| [0103-binary-tree-zigzag-level-order-traversal](./0103-binary-tree-zigzag-level-order-traversal) |
| [0104-maximum-depth-of-binary-tree](./0104-maximum-depth-of-binary-tree) |
| [0105-construct-binary-tree-from-preorder-and-inorder-traversal](./0105-construct-binary-tree-from-preorder-and-inorder-traversal) |
| [0106-construct-binary-tree-from-inorder-and-postorder-traversal](./0106-construct-binary-tree-from-inorder-and-postorder-traversal) |
| [0107-binary-tree-level-order-traversal-ii](./0107-binary-tree-level-order-traversal-ii) |
| [0108-convert-sorted-array-to-binary-search-tree](./0108-convert-sorted-array-to-binary-search-tree) |
| [0110-balanced-binary-tree](./0110-balanced-binary-tree) |
| [0112-path-sum](./0112-path-sum) |
| [0113-path-sum-ii](./0113-path-sum-ii) |
| [0114-flatten-binary-tree-to-linked-list](./0114-flatten-binary-tree-to-linked-list) |
| [0129-sum-root-to-leaf-numbers](./0129-sum-root-to-leaf-numbers) |
| [0199-binary-tree-right-side-view](./0199-binary-tree-right-side-view) |
| [0226-invert-binary-tree](./0226-invert-binary-tree) |
| [0230-kth-smallest-element-in-a-bst](./0230-kth-smallest-element-in-a-bst) |
| [0235-lowest-common-ancestor-of-a-binary-search-tree](./0235-lowest-common-ancestor-of-a-binary-search-tree) |
| [0236-lowest-common-ancestor-of-a-binary-tree](./0236-lowest-common-ancestor-of-a-binary-tree) |
| [0257-binary-tree-paths](./0257-binary-tree-paths) |
| [0404-sum-of-left-leaves](./0404-sum-of-left-leaves) |
| [0437-path-sum-iii](./0437-path-sum-iii) |
| [0450-delete-node-in-a-bst](./0450-delete-node-in-a-bst) |
| [0530-minimum-absolute-difference-in-bst](./0530-minimum-absolute-difference-in-bst) |
| [0543-diameter-of-binary-tree](./0543-diameter-of-binary-tree) |
| [0637-average-of-levels-in-binary-tree](./0637-average-of-levels-in-binary-tree) |
| [0700-search-in-a-binary-search-tree](./0700-search-in-a-binary-search-tree) |
| [0701-insert-into-a-binary-search-tree](./0701-insert-into-a-binary-search-tree) |
| [0783-minimum-distance-between-bst-nodes](./0783-minimum-distance-between-bst-nodes) |
| [0814-binary-tree-pruning](./0814-binary-tree-pruning) |
| [0889-construct-binary-tree-from-preorder-and-postorder-traversal](./0889-construct-binary-tree-from-preorder-and-postorder-traversal) |
| [0987-vertical-order-traversal-of-a-binary-tree](./0987-vertical-order-traversal-of-a-binary-tree) |
## Depth-First Search
|  |
| ------- |
| [0094-binary-tree-inorder-traversal](./0094-binary-tree-inorder-traversal) |
| [0098-validate-binary-search-tree](./0098-validate-binary-search-tree) |
| [0100-same-tree](./0100-same-tree) |
| [0101-symmetric-tree](./0101-symmetric-tree) |
| [0104-maximum-depth-of-binary-tree](./0104-maximum-depth-of-binary-tree) |
| [0110-balanced-binary-tree](./0110-balanced-binary-tree) |
| [0112-path-sum](./0112-path-sum) |
| [0113-path-sum-ii](./0113-path-sum-ii) |
| [0114-flatten-binary-tree-to-linked-list](./0114-flatten-binary-tree-to-linked-list) |
| [0129-sum-root-to-leaf-numbers](./0129-sum-root-to-leaf-numbers) |
| [0130-surrounded-regions](./0130-surrounded-regions) |
| [0133-clone-graph](./0133-clone-graph) |
| [0199-binary-tree-right-side-view](./0199-binary-tree-right-side-view) |
| [0207-course-schedule](./0207-course-schedule) |
| [0210-course-schedule-ii](./0210-course-schedule-ii) |
| [0226-invert-binary-tree](./0226-invert-binary-tree) |
| [0230-kth-smallest-element-in-a-bst](./0230-kth-smallest-element-in-a-bst) |
| [0235-lowest-common-ancestor-of-a-binary-search-tree](./0235-lowest-common-ancestor-of-a-binary-search-tree) |
| [0236-lowest-common-ancestor-of-a-binary-tree](./0236-lowest-common-ancestor-of-a-binary-tree) |
| [0257-binary-tree-paths](./0257-binary-tree-paths) |
| [0404-sum-of-left-leaves](./0404-sum-of-left-leaves) |
| [0417-pacific-atlantic-water-flow](./0417-pacific-atlantic-water-flow) |
| [0437-path-sum-iii](./0437-path-sum-iii) |
| [0463-island-perimeter](./0463-island-perimeter) |
| [0530-minimum-absolute-difference-in-bst](./0530-minimum-absolute-difference-in-bst) |
| [0543-diameter-of-binary-tree](./0543-diameter-of-binary-tree) |
| [0637-average-of-levels-in-binary-tree](./0637-average-of-levels-in-binary-tree) |
| [0684-redundant-connection](./0684-redundant-connection) |
| [0695-max-area-of-island](./0695-max-area-of-island) |
| [0733-flood-fill](./0733-flood-fill) |
| [0783-minimum-distance-between-bst-nodes](./0783-minimum-distance-between-bst-nodes) |
| [0814-binary-tree-pruning](./0814-binary-tree-pruning) |
| [0987-vertical-order-traversal-of-a-binary-tree](./0987-vertical-order-traversal-of-a-binary-tree) |
## Binary Tree
|  |
| ------- |
| [0094-binary-tree-inorder-traversal](./0094-binary-tree-inorder-traversal) |
| [0098-validate-binary-search-tree](./0098-validate-binary-search-tree) |
| [0100-same-tree](./0100-same-tree) |
| [0101-symmetric-tree](./0101-symmetric-tree) |
| [0102-binary-tree-level-order-traversal](./0102-binary-tree-level-order-traversal) |
| [0103-binary-tree-zigzag-level-order-traversal](./0103-binary-tree-zigzag-level-order-traversal) |
| [0104-maximum-depth-of-binary-tree](./0104-maximum-depth-of-binary-tree) |
| [0105-construct-binary-tree-from-preorder-and-inorder-traversal](./0105-construct-binary-tree-from-preorder-and-inorder-traversal) |
| [0106-construct-binary-tree-from-inorder-and-postorder-traversal](./0106-construct-binary-tree-from-inorder-and-postorder-traversal) |
| [0107-binary-tree-level-order-traversal-ii](./0107-binary-tree-level-order-traversal-ii) |
| [0108-convert-sorted-array-to-binary-search-tree](./0108-convert-sorted-array-to-binary-search-tree) |
| [0110-balanced-binary-tree](./0110-balanced-binary-tree) |
| [0112-path-sum](./0112-path-sum) |
| [0113-path-sum-ii](./0113-path-sum-ii) |
| [0114-flatten-binary-tree-to-linked-list](./0114-flatten-binary-tree-to-linked-list) |
| [0129-sum-root-to-leaf-numbers](./0129-sum-root-to-leaf-numbers) |
| [0199-binary-tree-right-side-view](./0199-binary-tree-right-side-view) |
| [0226-invert-binary-tree](./0226-invert-binary-tree) |
| [0230-kth-smallest-element-in-a-bst](./0230-kth-smallest-element-in-a-bst) |
| [0235-lowest-common-ancestor-of-a-binary-search-tree](./0235-lowest-common-ancestor-of-a-binary-search-tree) |
| [0236-lowest-common-ancestor-of-a-binary-tree](./0236-lowest-common-ancestor-of-a-binary-tree) |
| [0257-binary-tree-paths](./0257-binary-tree-paths) |
| [0404-sum-of-left-leaves](./0404-sum-of-left-leaves) |
| [0437-path-sum-iii](./0437-path-sum-iii) |
| [0450-delete-node-in-a-bst](./0450-delete-node-in-a-bst) |
| [0530-minimum-absolute-difference-in-bst](./0530-minimum-absolute-difference-in-bst) |
| [0543-diameter-of-binary-tree](./0543-diameter-of-binary-tree) |
| [0637-average-of-levels-in-binary-tree](./0637-average-of-levels-in-binary-tree) |
| [0700-search-in-a-binary-search-tree](./0700-search-in-a-binary-search-tree) |
| [0701-insert-into-a-binary-search-tree](./0701-insert-into-a-binary-search-tree) |
| [0783-minimum-distance-between-bst-nodes](./0783-minimum-distance-between-bst-nodes) |
| [0814-binary-tree-pruning](./0814-binary-tree-pruning) |
| [0889-construct-binary-tree-from-preorder-and-postorder-traversal](./0889-construct-binary-tree-from-preorder-and-postorder-traversal) |
| [0987-vertical-order-traversal-of-a-binary-tree](./0987-vertical-order-traversal-of-a-binary-tree) |
## Breadth-First Search
|  |
| ------- |
| [0100-same-tree](./0100-same-tree) |
| [0101-symmetric-tree](./0101-symmetric-tree) |
| [0102-binary-tree-level-order-traversal](./0102-binary-tree-level-order-traversal) |
| [0103-binary-tree-zigzag-level-order-traversal](./0103-binary-tree-zigzag-level-order-traversal) |
| [0104-maximum-depth-of-binary-tree](./0104-maximum-depth-of-binary-tree) |
| [0107-binary-tree-level-order-traversal-ii](./0107-binary-tree-level-order-traversal-ii) |
| [0112-path-sum](./0112-path-sum) |
| [0127-word-ladder](./0127-word-ladder) |
| [0130-surrounded-regions](./0130-surrounded-regions) |
| [0133-clone-graph](./0133-clone-graph) |
| [0199-binary-tree-right-side-view](./0199-binary-tree-right-side-view) |
| [0207-course-schedule](./0207-course-schedule) |
| [0210-course-schedule-ii](./0210-course-schedule-ii) |
| [0226-invert-binary-tree](./0226-invert-binary-tree) |
| [0404-sum-of-left-leaves](./0404-sum-of-left-leaves) |
| [0417-pacific-atlantic-water-flow](./0417-pacific-atlantic-water-flow) |
| [0463-island-perimeter](./0463-island-perimeter) |
| [0530-minimum-absolute-difference-in-bst](./0530-minimum-absolute-difference-in-bst) |
| [0637-average-of-levels-in-binary-tree](./0637-average-of-levels-in-binary-tree) |
| [0684-redundant-connection](./0684-redundant-connection) |
| [0695-max-area-of-island](./0695-max-area-of-island) |
| [0733-flood-fill](./0733-flood-fill) |
| [0783-minimum-distance-between-bst-nodes](./0783-minimum-distance-between-bst-nodes) |
| [0987-vertical-order-traversal-of-a-binary-tree](./0987-vertical-order-traversal-of-a-binary-tree) |
| [0994-rotting-oranges](./0994-rotting-oranges) |
## Counting Sort
|  |
| ------- |
| [0561-array-partition](./0561-array-partition) |
| [1051-height-checker](./1051-height-checker) |
## Binary Search Tree
|  |
| ------- |
| [0098-validate-binary-search-tree](./0098-validate-binary-search-tree) |
| [0108-convert-sorted-array-to-binary-search-tree](./0108-convert-sorted-array-to-binary-search-tree) |
| [0230-kth-smallest-element-in-a-bst](./0230-kth-smallest-element-in-a-bst) |
| [0235-lowest-common-ancestor-of-a-binary-search-tree](./0235-lowest-common-ancestor-of-a-binary-search-tree) |
| [0450-delete-node-in-a-bst](./0450-delete-node-in-a-bst) |
| [0530-minimum-absolute-difference-in-bst](./0530-minimum-absolute-difference-in-bst) |
| [0700-search-in-a-binary-search-tree](./0700-search-in-a-binary-search-tree) |
| [0701-insert-into-a-binary-search-tree](./0701-insert-into-a-binary-search-tree) |
| [0783-minimum-distance-between-bst-nodes](./0783-minimum-distance-between-bst-nodes) |
## Design
|  |
| ------- |
| [0303-range-sum-query-immutable](./0303-range-sum-query-immutable) |
## Bucket Sort
|  |
| ------- |
| [0347-top-k-frequent-elements](./0347-top-k-frequent-elements) |
| [0692-top-k-frequent-words](./0692-top-k-frequent-words) |
## Quickselect
|  |
| ------- |
| [0347-top-k-frequent-elements](./0347-top-k-frequent-elements) |
| [0973-k-closest-points-to-origin](./0973-k-closest-points-to-origin) |
## Trie
|  |
| ------- |
| [0692-top-k-frequent-words](./0692-top-k-frequent-words) |
## Geometry
|  |
| ------- |
| [0973-k-closest-points-to-origin](./0973-k-closest-points-to-origin) |
## K-D Tree
|  |
| ------- |
| [0973-k-closest-points-to-origin](./0973-k-closest-points-to-origin) |
## Boyer–Moore Majority Vote Algorithm
|  |
| ------- |
| [0229-majority-element-ii](./0229-majority-element-ii) |
## Union-Find
|  |
| ------- |
| [0130-surrounded-regions](./0130-surrounded-regions) |
| [0684-redundant-connection](./0684-redundant-connection) |
| [0695-max-area-of-island](./0695-max-area-of-island) |
## Graph Theory
|  |
| ------- |
| [0133-clone-graph](./0133-clone-graph) |
| [0207-course-schedule](./0207-course-schedule) |
| [0210-course-schedule-ii](./0210-course-schedule-ii) |
| [0684-redundant-connection](./0684-redundant-connection) |
## Topological Sort
|  |
| ------- |
| [0207-course-schedule](./0207-course-schedule) |
| [0210-course-schedule-ii](./0210-course-schedule-ii) |
## Directed Acyclic Graph
|  |
| ------- |
| [0207-course-schedule](./0207-course-schedule) |
## Bidirectional Search
|  |
| ------- |
| [0127-word-ladder](./0127-word-ladder) |
## Merge Sort
|  |
| ------- |
| [0023-merge-k-sorted-lists](./0023-merge-k-sorted-lists) |
## Tournament Sort
|  |
| ------- |
| [0023-merge-k-sorted-lists](./0023-merge-k-sorted-lists) |
## Bracket Sequences
|  |
| ------- |
| [1021-remove-outermost-parentheses](./1021-remove-outermost-parentheses) |
## Binary Indexed Tree
|  |
| ------- |
| [2913-subarrays-distinct-element-sum-of-squares-i](./2913-subarrays-distinct-element-sum-of-squares-i) |
## Segment Tree
|  |
| ------- |
| [2913-subarrays-distinct-element-sum-of-squares-i](./2913-subarrays-distinct-element-sum-of-squares-i) |
<!---LeetCode Topics End-->

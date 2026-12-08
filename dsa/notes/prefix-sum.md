# Prefix sum

**When:** totals of a continuous stretch, especially asked repeatedly
**Idea:** new total = old total + current number
**Remember:** total (number), result (list)
**Steps:** before: set up both | each number: add, then save | after: return
**Trace:** [1,2,3] -> totals 1, 3, 6 -> [1,3,6]
**Range sum:** prefix[right] - prefix[left-1]  (left = 0: prefix[right])
**Cost:** O(n) time to build, O(1) per range question, O(n) space for the list
**My mistakes:** (fill after coding)
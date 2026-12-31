---
builds_on: sorting, greedy
questions: mcq-intervals-sort, fc-merge-intervals, fc-non-overlapping, fill-merge-intervals, fill-merge-intervals-2, mcq-overlap-test, mcq-touching, mcq-rooms-needed, mcq-rooms-heap, mcq-intervals-cost
---
# Intervals

Problems about ranges such as meetings or bookings. Sort them first and most become a single pass.

## The idea
Two intervals overlap when each starts before the other ends. After sorting, you only need to compare each interval with the last one you kept.

- **Merging** them: sort by **start**.
- **Keeping as many as possible** without overlap: sort by **end**, because finishing early leaves the most room.

## Walkthrough
```text
sorted by start: [1,3] [2,6] [8,10]
keep [1,3]
[2,6] starts at 2 <= 3  -> merge into [1,6]
[8,10] starts at 8 > 6  -> new interval
result: [1,6] [8,10]
```

## Template
```python
def merge(intervals):
    out = []
    for start, end in sorted(intervals):
        if out and start <= out[-1][1]:
            out[-1][1] = max(out[-1][1], end)
        else:
            out.append([start, end])
    return out

def max_non_overlapping(intervals):
    count, free_at = 0, float("-inf")
    for start, end in sorted(intervals, key=lambda iv: iv[1]):
        if start >= free_at:
            count += 1
            free_at = end
    return count

assert merge([(1, 3), (8, 10), (2, 6)]) == [[1, 6], [8, 10]]
assert max_non_overlapping([(1, 2), (2, 3), (3, 4), (1, 3)]) == 3
```

## Cost
O(n log n) for the sort, then O(n).

## Spot it when
- Meeting rooms, calendars, "minimum removals", "minimum arrows".

## Watch out for
- Decide whether touching ends count as overlapping.
- Use `max` when merging: the new interval may sit inside the old one.

## Connections
- [[sorting]]: the essential first step.
- [[greedy]]: sorting by end is a greedy choice.
- [[heaps]]: track how many rooms are busy at once.

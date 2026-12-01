# Day 1: Dusty Shed

Good start, it seems that I had some muscle memory for Python! However I did use a lot of references, but I guess, and hope, that I will need those less in the future.

For todays music, I listened to some generic [Lofi Jazz Tokyo Playlist](https://www.youtube.com/watch?v=gvjTDhrPgIc)

## Pointers:
- `sorted()` takes three arguments: iterable, key, reverse. Which mean:
  - iterable : the sequence to sort, can be a list, dictionary, tuple etc.
  - key : Optional, A Function to execute to decide the order. In this case `dict.get`, `lambda k: dict[k]` is the same.
  - reverse : Optional, A Boolean. False for ascending, True for descending. Default is False
- Instead of `sorted()` I could've used `heapq`. As far as I know, that would be faster and wouldn't sort the whole dict. But I'll try to survive without imports as long as possible.
- Also I could've used `itemgetter` from `operator`, but that also would've needed an import.
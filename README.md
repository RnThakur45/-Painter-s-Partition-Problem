# -Painter-s-Partition-Problem
Painter's Partition Problem - Binary Search
📝 Problem Statement

Given an array a[] where each element represents the time required to paint a board, and an integer m representing the number of painters, assign boards such that:

    Each painter paints contiguous boards

    A board is painted by only one painter

    All painters can work simultaneously

    The goal is to minimize the maximum time taken by any painter

💡 Approach: Binary Search on Answer

This problem is solved using Binary Search because:

    The minimum time required is the time of the largest board

    The maximum time required is the sum of all boards (one painter paints all)

We search within this range to find the minimum possible maximum time.

🔍 Feasibility Check

For a given time limit mid:

    Assign boards sequentially to painters

    If a painter exceeds mid, assign a new painter

    If painters needed exceed m, the allocation is invalid

⚙️ Algorithm Steps

If painters > boards, return max(a)

Set:

    low = max(a)

    high = sum(a)

    Apply binary search:

    If allocation is valid, try a smaller maximum time

    Else, increase the allowed time

Return the minimum feasible time
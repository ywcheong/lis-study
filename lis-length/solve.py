"""
ASSUME THAT, there is no duplicative numbers in this simplest problem.
"""

INF = float("inf")

def parametric_search(start, end, cond):
    # find (p, p+1) s.t. cond[p] = false && cond[p+1] = true

    # print(f"psearch [{start} -> {end}] called")

    assert not cond(start)
    assert cond(end)
    assert start < end
    
    while start + 1 < end:  # X _ O
        # print(f"psearch [{start} -> {end}] iteration")
        mid = (start + end) // 2
        if cond(mid):   # X O O
            end = mid
        else:           # X X O
            start = mid

    assert start + 1 == end
    assert not cond(start)
    assert cond(end)

    # return false, true
    return (start, end)


def solve(L):
    size = len(L)

    if size == 0:
        return 0

    if size == 1:
        return 1

    # ranks[i] : for the IS of length i, the terminal value is rank[i]
    ranks = [INF] * (size + 1)
    ranks[0] = -INF

    for (_, updating_value) in enumerate(L):
        # put v into possible smallest index i, such that ranks[i] < v <= rank[]
        
        #          v 7 ~ 10
        # ninf 2 6 10 14 pinf ...

        #                v 10 ~ 13   
        # ninf 2 6 10 14 pinf ...

        def updating_cond(i):
            return ranks[i] > updating_value

        _, updating_index = parametric_search(0, size, updating_cond)

        # print(f"ranks[{updating_index}] = {ranks[updating_index]} -> {updating_value}")
        ranks[updating_index] = updating_value

    if ranks[size] != INF:
        return size

    def return_cond(i):
        return ranks[i] == INF

    result, _ = parametric_search(0, size, return_cond)
    return result

L = list(map(int, input().split()))
print(solve(L))

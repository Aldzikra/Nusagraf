from math import log1p

def gap_score(alone: int, both: int, max_alone: int, max_both: int) -> int:
    if max_alone == 0:
        return 0
    
    busy = log1p(alone) / log1p(max_alone)
    rare = 1 - log1p(both) / log1p(max_both) if max_both else 1
    
    return round(100 * busy * rare)
#TLB Simulation - Version 2
import random

TLB_SIZE = 4
MEMORY_TIME = 100
TLB_TIME = 20
PAGE_RANGE = 10

def simulate(n_accesses=100, tlb_size=TLB_SIZE):
    tlb = []
    hits = 0
    misses = 0

    for _ in range(n_accesses):
        page = random.randint(0, PAGE_RANGE - 1)

        if page in tlb:
            hits += 1
        else:
            misses += 1
            if len(tlb) >= tlb_size:
                tlb.pop(0) #FIFO replacement implemented
            tlb.append(page)
            
#hit/miss calculation
    h = hits / (hits + misses)
    emat = h * (TLB_TIME + MEMORY_TIME) + (1 - h) * (TLB_TIME + 2 * MEMORY_TIME) #EMAT calculated

    print("\n--- TLB Simulation Result ---")
    print("Total Accesses:", n_accesses)
    print("TLB Hits:", hits)
    print("TLB Misses:", misses)
    print("Hit Ratio:", round(h, 2))
    print("EMAT:", round(emat, 2), "ns")

if __name__ == "__main__":
    simulate()
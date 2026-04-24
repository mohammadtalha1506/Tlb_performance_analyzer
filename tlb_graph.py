import random
import matplotlib.pyplot as plt
import os

# Fix randomness so graph looks same every time
random.seed(42)

# Constants
MEMORY_ACCESSES = 100
PAGE_RANGE = 10

# Function to simulate TLB
def simulate_tlb(tlb_size):
    tlb = []
    hits = 0
    misses = 0

    for _ in range(MEMORY_ACCESSES):
        page = random.randint(0, PAGE_RANGE - 1)

        if page in tlb:
            hits += 1
        else:
            misses += 1
            if len(tlb) >= tlb_size:
                tlb.pop(0)  # FIFO replacement
            tlb.append(page)

    return hits / (hits + misses)

# TLB sizes to test
tlb_sizes = [2, 4, 6, 8, 10]

# Calculate hit ratios
hit_ratios = []
for size in tlb_sizes:
    ratio = simulate_tlb(size)
    hit_ratios.append(ratio)

# Create screenshots folder if not exists
os.makedirs("screenshots", exist_ok=True)

# Plot graph
plt.figure()
plt.plot(tlb_sizes, hit_ratios, marker='o')
plt.xlabel("TLB Size")
plt.ylabel("Hit Ratio")
plt.title("TLB Size vs Hit Ratio")
plt.grid()

# Save graph as image (MOST IMPORTANT)
plt.savefig("screenshots/tlb_graph.png")

# Close plot (prevents hanging issues)
plt.close()

# Confirmation message
print("✅ Graph saved successfully!")
print("📁 Location: screenshots/tlb_graph.png")
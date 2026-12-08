from collections import deque, OrderedDict


def show(page, frames, fault):
    status = "FAULT" if fault else "HIT"
    print(f"{page:>3} -> {str(list(frames)):<12} {status}")


def fifo(pages, capacity):
    frames = deque()
    faults = 0
    for page in pages:
        fault = page not in frames
        if fault:
            faults += 1
            if len(frames) == capacity:
                frames.popleft()
            frames.append(page)
        show(page, frames, fault)
    return faults


def lru(pages, capacity):
    frames = OrderedDict()
    faults = 0
    for page in pages:
        fault = page not in frames
        if fault:
            faults += 1
            if len(frames) == capacity:
                frames.popitem(last=False)
            frames[page] = True
        else:
            frames.move_to_end(page)
        show(page, frames, fault)
    return faults


def optimal(pages, capacity):
    frames = []
    faults = 0
    for i, page in enumerate(pages):
        fault = page not in frames
        if fault:
            faults += 1
            if len(frames) < capacity:
                frames.append(page)
            else:
                farthest, victim = -1, None
                for f in frames:
                    try:
                        next_use = pages[i + 1:].index(f)
                    except ValueError:  # never used again -> best victim
                        victim = f
                        break
                    if next_use > farthest:
                        farthest, victim = next_use, f
                frames[frames.index(victim)] = page
        show(page, frames, fault)
    return faults


if __name__ == "__main__":
    pages = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1]
    capacity = 3
    total = len(pages)

    results = {}
    for name, algo in [("FIFO", fifo), ("LRU", lru), ("Optimal", optimal)]:
        print(f"\n--- {name} ---")
        results[name] = algo(pages, capacity)

    print("\nSummary:")
    for name, faults in results.items():
        hits = total - faults
        print(f"{name:<8} faults = {faults:<3} ({faults / total:.2%})   "
              f"hits = {hits:<3} ({hits / total:.2%})")
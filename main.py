import random, time
from search_algorithms import recursive_binary_search, iterative_binary_search, sequential_search

# --- Small test ---
arr = [1,3,5,7,9]
for t in [5,4]:
    print(f"Searching {t}: Seq={sequential_search(arr,t)}, Iter={iterative_binary_search(arr,t)}, Rec={recursive_binary_search(arr,t,0,len(arr)-1)}")

# --- Randomized testing ---
sizes = [100,1000,5000,10000]
trials = 5
print("\nSize    Seq(us)    Iter(us)    Rec(us)")

for n in sizes:
    seq, iter_, rec = 0,0,0
    for _ in range(trials):
        a = sorted(random.randint(1,n*10) for _ in range(n))
        t_s, t_f = random.choice(a), -1

        start=time.perf_counter()
        sequential_search(a,t_s); sequential_search(a,t_f)
        seq += (time.perf_counter()-start)*1e6

        start=time.perf_counter()
        iterative_binary_search(a,t_s); iterative_binary_search(a,t_f)
        iter_ += (time.perf_counter()-start)*1e6

        start=time.perf_counter()
        recursive_binary_search(a,t_s,0,len(a)-1); recursive_binary_search(a,t_f,0,len(a)-1)
        rec += (time.perf_counter()-start)*1e6

    print(f"{n:<7}{seq/trials:<11.2f}{iter_/trials:<11.2f}{rec/trials:<11.2f}")

import numpy as np

n = np.random.randint(20, 51)
adj = np.random.randint(0, 2, (n, n))

A = adj.copy()
Ak = adj.copy()
S = adj.copy()
for _ in range(2, n + 1):
    Ak = ((Ak @ A) > 0).astype(int)
    S = S + Ak
path = (S > 0).astype(int)

off = ~np.eye(n, dtype=bool)

# Semi-connected: a path i->j or j->i for every pair
semi_connected = (path | path.T)[off].all()

# Strongly connected: a path i->j AND j->i for every pair
strongly_connected = (path & path.T)[off].all()

# Degrees
diff = adj.sum(axis=1) - adj.sum(axis=0)
balanced = (np.abs(diff) <= 1).all() and (diff == 1).sum() <= 1 and (diff == -1).sum() <= 1
all_equal = (diff == 0).all()

print(f"n = {n}")
print("Semi-connected:", semi_connected)
print("Strongly connected:", strongly_connected)
print("Eulerian path exists:", semi_connected and balanced)
print("Eulerian cycle exists:", strongly_connected and all_equal)
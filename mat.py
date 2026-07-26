import numpy as np

gamma = 0.9

P1 = np.array([
    [0.5, 0, 0.5],
    [0.25, 0.5, 0.25],
    [0, 15/16, 1/16]
])

P2 = np.array([
    [0.75, 0, 0.25],
    [0.5, 0.25, 0.25],
    [0, 0, 1]
])

r1 = np.array([1,1,1])
r2 = 10*(1 - P2[:,2])

policies = {
    "pi1": np.array([[1,0],[1,0],[1,0]]),
    "pi2": np.array([[1,0],[0,1],[1,0]]),
    "pi3": np.array([[0,1],[0,1],[1,0]])
}
mean=np.array([0.0,0.0,0.0])
for name, pi in policies.items():
    P = pi[:,0][:,None]*P1 + pi[:,1][:,None]*P2
    r = pi[:,0]*r1 + pi[:,1]*r2
    v = np.linalg.solve(np.eye(3) - gamma*P, r)
    mean+=v
    
    print(name, v)

import numpy as np

gamma = 0.9

P_pi = np.array([
    [7/12, 0, 5/12],
    [5/12, 1/3, 1/4],
    [0, 15/16, 1/16]
])

r_pi = np.array([19/6, 16/3, 1])

v = np.linalg.solve(np.eye(3) - gamma*P_pi, r_pi)
print("v^π =", v)
print(mean/3)

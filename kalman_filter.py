import numpy as np 

ndim, dt = 4, 1
motion_mat = np.eye(2 * ndim, 2 * ndim)

for i in range(ndim):
    motion_mat[i, ndim + i] = dt

print(motion_mat)

std_pos = [1,1,1,1]
std_vel = [2,2,2,2]

print(np.diag(np.square(np.r_[std_pos, std_vel])))
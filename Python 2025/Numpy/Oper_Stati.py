# Operation and Statistics
import numpy as np
a=np.array([1,2,3])
b=np.array([4,5,6])
print(a + 4)
print(a * 2)
print(np.sqrt(a))      # Square root: [1. 1.414 1.732]
print(np.exp(a))       # Exponential: [2.718 7.389 20.085]
print(np.log(a))       # Natural log: [0. 0.693 1.0986]
print(np.sin(a))       # Trigonometric sine
print(np.abs([-1, -2])) # Absolute give only positive value: [1 2]
#-------------------------------------------
c = np.array([1.234, 2.567, 3.891])
print(np.round(c, 1))  # [1.2 2.6 3.9]
print(np.floor(c))     # [1. 2. 3.]
print(np.ceil(c))      # [2. 3. 4.]
print(np.trunc(c))     # [1. 2. 3.]
#-------------------------------------------
arr = np.array([[1, 2, 3], [4, 5, 6]])

print(np.sum(arr))       # Total sum: 21
print(np.mean(arr))      # Mean: 3.5
print(np.median(arr))    # Median: 3.5
print(np.std(arr))       # Standard deviation
print(np.var(arr))       # Variance
print(np.min(arr))       # Minimum value: 1
print(np.max(arr))       # Maximum value: 6
print(np.argmin(arr))    # Index of minimum value: 0
print(np.argmax(arr))    # Index of maximum value: 5
print(np.percentile(arr, q=50))  # 50th percentile (median): 3.5
#----------------------Axis-Wise---------------------
print(arr.sum(axis=0))   # Sum columns: [5 7 9]
print(arr.sum(axis=1))   # Sum rows: [6 15]
print(arr.mean(axis=0))  # Column means: [2.5 3.5 4.5]
#----------------Matrix Operation---------------------
mat1 = np.array([[1, 2], [3, 4]])
mat2 = np.array([[5, 6], [7, 8]])

print(np.dot(mat1, mat2))  # Matrix multiplication
print(mat1 @ mat2)         # Alternative matrix multiplication
print(np.linalg.inv(mat1)) # Matrix inverse
print(np.linalg.det(mat1)) # Determinant
print(np.linalg.eig(mat1)) # Eigenvalues and eigenvectors

# Random numbers between 0 and 1
print(np.random.rand(3))        # 1D array
print(np.random.rand(2, 3))     # 2D array

# Random integers
print(np.random.randint(1, 10, size=(2, 3)))  # 2x3 matrix of ints 1-9

# Normal distribution
print(np.random.normal(0, 1, 5))  # 5 samples from N(0,1)

#------------------- Normalization -------------------
data = np.random.rand(100) * 100
normalized = (data - np.min(data)) / (np.max(data) - np.min(data))
print(normalized)  # Normalized data between 0 and 1
#------------------- Standardization ------------------ 
data = np.random.rand(100) * 100
standardized = (data - np.mean(data)) / np.std(data)
print(standardized)  # Standardized data with mean 0 and std 1
#------------------- Z-Score Normalization ------------
data = np.random.rand(100) * 100
z_score = (data - np.mean(data)) / np.std(data)
print(z_score)  # Z-score normalized data
#------------------- Min-Max Normalization ------------

#----------------Distance Calculator-------------------
point1 = np.array([1, 2, 3])
point2 = np.array([4, 5, 6])
distance = np.linalg.norm(point1 - point2)  # Euclidean distance
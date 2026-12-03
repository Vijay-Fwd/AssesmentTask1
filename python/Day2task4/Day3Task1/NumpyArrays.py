
import numpy as np

# 1. Create a NumPy array (4 students x 3 subjects)
marks = np.array([
    [70, 80, 90],
    [60, 75, 85],
    [88, 92, 79],
    [55, 65, 70]
])

# Print shape, dtype and size
print("Shape:", marks.shape)
print("Data Type:", marks.dtype)
print("Size:", marks.size)

# 2. Slice first two students and last subject
print("\nFirst two students and last subject:")
print(marks[:2, -1])

# 3. Calculate student averages (axis=1)
student_avg = np.mean(marks, axis=1)
print("\nStudent averages:", np.round(student_avg, 2))

# 4. Calculate subject averages (axis=0)
subject_avg = np.mean(marks, axis=0)
print("Subject averages:", subject_avg)

# 5. Broadcasting - Add 5 grace marks
grace_marks = marks + 5
print("\nMarks after adding grace marks:")
print(grace_marks)

# 6. Weighted scores using np.dot()
weights = np.array([0.3, 0.3, 0.4])

weighted_scores = np.dot(marks, weights)
print("\nWeighted scores:", weighted_scores)

# 7. Reshape np.arange(12) into 3x4
arr = np.arange(12)
reshaped_arr = arr.reshape(3, 4)

print("\nReshaped array:")
print(reshaped_arr)

import numpy as np

print("=== Task 1: Profile Structured Array ===")
# Define the custom data types
dt = np.dtype([('name', 'U20'), ('age', 'i4'), ('weight', 'f4')])

# Add student profile data
profiles = np.array([('Alice', 23, 62.5), 
                     ('Bob', 19, 78.2), 
                     ('Charlie', 21, 70.0)], dtype=dt)
print("Original Profiles:\n", profiles)

# Sort strictly by the 'age' field
sorted_profiles = np.sort(profiles, order='age')
print("\nProfiles Sorted by Age:\n", sorted_profiles)


print("\n=== Task 2: Coordinate Space & Euclidean Distance ===")
# Define point structure
point_dt = np.dtype([('x', 'i4'), ('y', 'i4')])
points = np.array([(1, 2), (4, 6), (7, 2)], dtype=point_dt)
print("Points:\n", points)

num_points = len(points)
print("\nPairwise Euclidean Distances:")
for i in range(num_points):
    for j in range(i + 1, num_points):
        p1 = points[i]
        p2 = points[j]
        # Standard Distance Formula: sqrt((x2-x1)^2 + (y2-y1)^2)
        dist = np.sqrt((p2['x'] - p1['x'])**2 + (p2['y'] - p1['y'])**2)
        print(f"Distance between Point {p1} and Point {p2} -> {dist:.2f}")
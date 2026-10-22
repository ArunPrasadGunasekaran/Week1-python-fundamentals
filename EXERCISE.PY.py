import matplotlib.pyplot as plt

# Given data
junction_A = [
    [2, 4, 6],
    [8, 6, 4],
    [2, 1, 0]
]

junction_B = [
    [9, 7, 5],
    [3, 5, 7],
    [1, 3, 5]
]

# First subplot
plt.subplot(2, 1, 1)
plot1 = plt.imshow(junction_A, cmap='cool')
plt.colorbar(plot1)
plt.title("Color Plot 1")

# Second subplot
plt.subplot(2, 1, 2)
plot2 = plt.imshow(junction_B, cmap='hot')
plt.colorbar(plot2)
plt.title("Color Plot 2")

# Adjust spacing
plt.tight_layout()

# Display plots
plt.show()
def max_area(height):
    max_water = 0
    left = 0
    right = len(height) - 1
    
    while left < right:
        # Calculate the width between the two vertical lines
        width = right - left
        
        # The water height is limited by the shorter of the two lines
        current_height = min(height[left], height[right])
        
        # Calculate current water volume
        current_water = width * current_height
        
        # Update our record if this container holds more water
        max_water = max(max_water, current_water)
        
        # Move the pointer pointing to the shorter line inward
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
            
    return max_water

# --- Test Cases ---
# This array represents walls of heights 1, 8, 6, 2, 5, 4, 8, 3, 7
wall_heights = [1, 8, 6, 2, 5, 4, 8, 3, 7]

print(f"Wall heights: {wall_heights}")
print(f"Maximum water container can hold: {max_area(wall_heights)}")
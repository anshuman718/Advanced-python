"""
1. The Universal Blueprint (The Mental Model)

Think of every pattern as a grid or a table made of Rows and Columns.
• The Outer Loop controls the Rows (moving from top to bottom).
• The Inner Loop controls the Columns (moving from left to right inside that specific row)"""

def print_pattern_x_times():
   n = int(input("Enter the number: "))
   for i in range(1,n+1):
    print("*"*i,end="      ") # end helps us to print in the same line

print_pattern_x_times()
print_pattern_x_times()
print_pattern_x_times()



n = 4
for i in range(1,n+1):
    for j in range(i):
        print("*",end=" ")
    print()


# write a program to print this pattern :
"""&&&
   & &
   &&&&&&
   &
   &        &
   &&&&&&&&
   &&"""


# Store each unique row in a list
pattern = [
    "&&&",
    "   & &",
    "   &&&&&&",
    "   &",
    "   &        &",
    "   &&&&&&&&",
    "   &&"
]

# The outer loop prints each row dynamically
for row in pattern:
    print(row)



pattern = ["&&&", "   & &", "   &&&&&&", "   &", "   &        &", "   &&&&&&&&", "   &&"]

i = 0
while i < len(pattern):
    print(pattern[i])
    i += 1


# _________________---------------------------_________________________007JAMESBOND:

# Matrix mapping: each line represents a row (0 to 6)
# The nested loops look at the row index 'i' and print specific string formats
for i in range(7):
    if i == 0:
        # Row 0: 3 symbols
        for j in range(3): print("&", end="")
    elif i == 1:
        # Row 1: 3 spaces, 1 symbol, 1 space, 1 symbol
        print("   & &", end="")
    elif i == 2:
        # Row 2: 3 spaces, 6 symbols
        print("   ", end="")
        for j in range(6): print("&", end="")
    elif i == 3:
        # Row 3: 3 spaces, 1 symbol
        print("   &", end="")
    elif i == 4:
        # Row 4: Custom spacing between two characters
        print("   &        &", end="")
    elif i == 5:
        # Row 5: 3 spaces, 8 symbols
        print("   ", end="")
        for j in range(8): print("&", end="")
    elif i == 6:
        # Row 6: 3 spaces, 2 symbols
        print("   &&", end="")
        
    print() # Break to the next row


# -------------------------------------------------------------------------



"""

      col 0  col 1  col 2  col 3  col 4
row 0   *      *      *      *      *     <- row == 0
row 1   *                           *     <- col == 0 or col == 4
row 2   *                           *     <- col == 0 or col == 4
row 3   *                           *     <- col == 0 or col == 4
row 4   *      *      *      *      *     <- row == 4
"""


"""      col 0  col 1  col 2  col 3  col 4
row 0   *                           *     <- row == col (0,0) or row + col == 4 (0,4)
row 1          *             *            <- row == col (1,1) or row + col == 4 (1,3)
row 2                 *                   <- row == col (2,2) or row + col == 4 (2,2)
row 3          *             *            <- row == col (3,3) or row + col == 4 (3,1)
row 4   *                           *     <- row == col (4,4) or row + col == 4 (4,0)
"""

# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$

n = 5  # Size of the grid (5 rows, 5 columns)

for row in range(n):
    for col in range(n):
        # THE MAGIC HAPPENS HERE: Define your shape formula
        if (row + col == n + 1) or (row == col):
            print("*", end=" ")
        else:
            print(" ", end=" ") # Print an empty space if the condition is false
    print()  # Move to the next line after finishing a row

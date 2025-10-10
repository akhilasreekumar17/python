class Spiral_Matrix:
    def __init__(self, size):
        self.size = size

    def clockwise_spiralmatrix(self):
        top_row, bottom_row = 0, self.size - 1
        left_column, right_column = 0, self.size - 1
        num = 1
        matrix = [[0] * self.size for _ in range(self.size)]

        while left_column <= right_column and top_row <= bottom_row:
            for top in range(left_column, right_column + 1):
                matrix[top_row][top] = num
                num += 1
            top_row += 1

            for right in range(top_row, bottom_row + 1):
                matrix[right][right_column] = num
                num += 1
            right_column -= 1

            for bottom in range(right_column, left_column - 1, -1):
                matrix[bottom_row][bottom] = num
                num += 1
            bottom_row -= 1

            for left in range(bottom_row, top_row - 1, -1):
                matrix[left][left_column] = num
                num += 1
            left_column += 1

        width = len(str(self.size * self.size))
        for row in matrix:
            print(" ".join(f"{x:>{width}}" for x in row))

    def anticlockwise_spiralmatrix(self):
        top_row, bottom_row = 0, self.size - 1
        left_column, right_column = 0, self.size - 1
        num = 1
        matrix = [[0] * self.size for _ in range(self.size)]

        while left_column <= right_column and top_row <= bottom_row:
            for left in range(top_row, bottom_row + 1):
                matrix[left][left_column] = num
                num += 1
            left_column += 1

            for bottom in range(left_column, right_column + 1):
                matrix[bottom_row][bottom] = num
                num += 1
            bottom_row -= 1

            for right in range(bottom_row, top_row - 1, -1):
                matrix[right][right_column] = num
                num += 1
            right_column -= 1

            for top in range(right_column, left_column - 1, -1):
                matrix[top_row][top] = num
                num += 1
            top_row += 1

        width = len(str(self.size * self.size))
        for row in matrix:
            print(" ".join(f"{x:>{width}}" for x in row))


# -----------------------------
# Main Program
# -----------------------------
while True:
    try:
        print("\nChoose an option:")
        print("1. Clockwise Spiral")
        print("2. Anti-Clockwise Spiral")
        print("3. Exit")

        choice = int(input("Enter your choice (1/2/3): "))

        if choice == 3:
            print("Program Exits!!! 👋")
            break

        elif choice in (1, 2):
            size = int(input("Enter the size of the matrix (n ≥ 2): "))
            if size < 2:
                print("Please enter a number ≥ 2.")
                continue

            spiral = Spiral_Matrix(size)
            print("\nGenerated Spiral Matrix:\n")
            if choice == 1:
                spiral.clockwise_spiralmatrix()
            else:
                spiral.anticlockwise_spiralmatrix()

        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

    except ValueError:
        print("Invalid input. Please enter numbers only.")

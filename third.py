# Write a class that uses __add__ to add  3X3 Matrix
# example
# m1
# [[1, 2, 3],
# [4, 5, 6],
# [7, 8, 9]]
# m2
# [[8, 7, 6],
# [5, 4, 3],
# [2, 1, 0]]

# sum
# [[9, 9, 9],
# [9, 9, 9],
# [9, 9, 9]]

m1 = [[1, 2, 3, 8],[4, 5, 6, 7],[7, 8, 9, 1], [7, 8, 9, 0]]

m2 = [[1, 2, 3, 8],[4, 5, 6, 7],[7, 8, 9, 1], [7, 8, 9, 0]]




class Matrixadd:
    def __init__(self, matrix):
        self.matrix = matrix
    
    def __add__(self, other):
        result = [[0] * len(self.matrix[0]) for _ in range(len(self.matrix))]
        for i in range(len(self.matrix)):
            for j in range(len(self.matrix[0])):
                result[i][j] = self.matrix[i][j] + other.matrix[i][j]
        return Matrixadd(result)

matrix1 = Matrixadd(m1)
matrix2 = Matrixadd(m2)
# print(matrix1.matrix)

obj = matrix1 + matrix2 

print(obj.matrix)


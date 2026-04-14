# Tool for CS4980 HW3
import re # <- just for matching labels

# init structure
# given in mat[i][j]
       #a  b  c  d  e
mat = [[0, 0, 0, 0, 0], # a
       [1, 0, 0, 0, 0], # b
       [5, 5, 0, 0, 0], # c
       [3, 3, 2, 0, 0], # d
       [5,5,3, 9, 0], # e
    ]

def transform(utm, x): # O(n^2) compute time complexity
    n = len(utm)
    new_mat = [[0 for _ in range(n)] for _ in range(n)]
    d = 0
    for i in range(n):
        d += utm[x][i]
    d= d/4 # this is our distance

    for i in range(n):
        for j in range(n):
            if utm[i][j] != 0:
                new_mat[i][j] = 0.5 * (utm[i][j] - utm[x][i] - utm[x][j]) + d
                # transform accordingly
            else: new_mat[i][j] = 0
    return new_mat

def upgma(utm, labels, counter=5):
    # get index of smallest distance
    # start depth at 0
    # Note: Labels MUST be single characters!
    # time complexity is O(N^3)

    if len(labels) <= 2 or counter < 1:
        return f"({labels[0]}, {labels[1]})"

    n = len(utm)
    minv = 1e9
    x, y = -1, -1

    for i in range(n):
        for j in range(n):
            if utm[i][j] != 0 and utm[i][j] < minv:
                x, y = i, j
                minv = utm[i][j]
    
    fbs = len(re.findall(r'[A-Z]', str(labels[x])))
    branch_size = len(re.findall(r'[A-Z]', str(labels[x]))) + len(re.findall(r'[A-Z]', str(labels[y])))

    new_mat = [[0 for _ in range(n)] for _ in range(n)]
        
    for i in range(n):
        for j in range(n):
            if (i == x or j == y or j==x or i==y) and utm[i][j] != 0:
                v1 = (utm[i][x]) # dist of i <-> x
                v2 = (utm[i][y]) # dist of i <-> y
                #print(f"{i} {j} {x} {y} | {v1} {v2}")
                
                new_mat[i][j] = round((fbs * v1 + v2)/branch_size, 2)
            else:
                new_mat[i][j] = utm[i][j]

    # reset states
    new_mat[x][y] = 0
    new_mat[y][x] = 0

    # we pop off the row at x
    # and the column at y
    new_mat.pop(y)
    for row in new_mat:
        row.pop(x)

    # mirror the lower triangle
    for i in range(n-1):
        for j in range(i):
            new_mat[j][i] = new_mat[i][j]
    keyval = (labels[x], labels[y])

    labels[min(x, y)]= keyval
    labels.pop(max(x, y))
    
    # debugger for the HW assignments
    print(new_mat, labels)

    return f"{upgma(new_mat, labels, counter-1)})"

print("-----Problem 1-----")
print(upgma(mat, ["A", "B", "C", "D", "E"]))

print("----Problem 2-----")
p4mat = transform(mat, 4)
print(f"p4mat: {p4mat}")
print(upgma(p4mat, ["A", "B", "C", "D", "E"]))

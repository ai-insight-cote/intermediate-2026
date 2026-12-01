import sys
from collections import deque

input = sys.stdin.readline

queue = deque([])

class Matrix:
    dx = [-1, 1, 0, 0]
    dy = [0, 0, -1, 1]

    def __init__(self, N):
        self.matrix = [[0] * (N + 1) for _ in range(N + 1)]
        self.N = N

    def get_xy(self, x, y):
        if not (1 <= x <= self.N) or not (1 <= y <= self.N):
            return None
        return self.matrix[x][y]

    def insert_xy(self, x, y, virus):
        self.matrix[x][y] = virus

N, K= map(int, input().split())

field = Matrix(N)

for x in range(1, N+1):

    line = map(int, input().split())
    for i, value in enumerate(line):
        y = i + 1
        if value > 0:
            queue.append((x,y,value,0))

        field.insert_xy(x,y,value)

S, X, Y = map(int, input().split())

queue = deque(sorted(queue, key=lambda item: item[2]))

while queue:
    x, y, virus, virus_sec = queue.popleft()
    
    if virus_sec == S:
        break
        
    for delta in range(4):
        nx = x + Matrix.dx[delta]
        ny = y + Matrix.dy[delta]
        num = field.get_xy(nx, ny)
        
        if num is None or num > 0:
            continue
            
        field.insert_xy(nx, ny, virus)
        queue.append((nx, ny, virus, virus_sec + 1))

print(field.get_xy(X, Y))
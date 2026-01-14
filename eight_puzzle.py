import pygame
from collections import deque
import heapq
import sys
import time

GOAL_STATE = ((1,2,3),
              (4,5,6),
              (7,8,0))

MOVES = [(-1,0),(1,0),(0,-1),(0,1)]

# ---------- Puzzle Functions ----------
def find_zero(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i,j

def swap(state,x1,y1,x2,y2):
    state = [list(row) for row in state]
    state[x1][y1], state[x2][y2] = state[x2][y2], state[x1][y1]
    return tuple(tuple(row) for row in state)

def get_neighbors(state):
    neighbors=[]
    x,y = find_zero(state)
    for dx,dy in MOVES:
        nx,ny = x+dx, y+dy
        if 0<=nx<3 and 0<=ny<3:
            neighbors.append(swap(state,x,y,nx,ny))
    return neighbors

# ---------- BFS ----------
def bfs_8puzzle(start):
    queue = deque([(start,[])])
    visited = set([start])
    while queue:
        state,path = queue.popleft()
        if state==GOAL_STATE:
            return path+[state]
        for neighbor in get_neighbors(state):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor,path+[state]))

# ---------- DFS ----------
def dfs_8puzzle(start):
    stack=[(start,[])]
    visited=set()
    while stack:
        state,path = stack.pop()
        if state==GOAL_STATE:
            return path+[state]
        if state not in visited:
            visited.add(state)
            for neighbor in get_neighbors(state):
                stack.append((neighbor,path+[state]))

# ---------- A* ----------
def heuristic(state):
    dist=0
    for i in range(3):
        for j in range(3):
            val=state[i][j]
            if val!=0:
                x,y = divmod(val-1,3)
                dist+=abs(i-x)+abs(j-y)
    return dist

def astar_8puzzle(start):
    pq=[]
    heapq.heappush(pq,(heuristic(start),0,start,[]))
    visited=set()
    while pq:
        f,g,state,path=heapq.heappop(pq)
        if state==GOAL_STATE:
            return path+[state]
        if state not in visited:
            visited.add(state)
            for neighbor in get_neighbors(state):
                heapq.heappush(pq,(g+1+heuristic(neighbor),g+1,neighbor,path+[state]))

# ---------- Pygame Visualization ----------
pygame.init()
CELL = 100
WIDTH, HEIGHT = CELL*3, CELL*3
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("8-Puzzle Solver - Press B/D/A")

WHITE=(255,255,255)
BLACK=(0,0,0)
BLUE=(100,100,255)
GREEN=(0,255,0)

FONT = pygame.font.SysFont(None,60)

def draw_state(state):
    screen.fill(WHITE)
    for i in range(3):
        for j in range(3):
            rect = pygame.Rect(j*CELL,i*CELL,CELL,CELL)
            pygame.draw.rect(screen,BLACK,rect,2)
            val=state[i][j]
            if val!=0:
                text=FONT.render(str(val),True,BLUE)
                screen.blit(text,(j*CELL+CELL//3,i*CELL+CELL//4))
    pygame.display.update()

# ---------- Main Loop ----------
start_state = ((1,2,3),(4,0,6),(7,5,8))
solution = [start_state]  # default empty

while True:
    draw_state(solution[0])  # show first state in solution
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_b:
                solution=bfs_8puzzle(start_state)
            if event.key==pygame.K_d:
                solution=dfs_8puzzle(start_state)
            if event.key==pygame.K_a:
                solution=astar_8puzzle(start_state)

            # Animate solution
            for state in solution:
                draw_state(state)
                pygame.time.delay(500)

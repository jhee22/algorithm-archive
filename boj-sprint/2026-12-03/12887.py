# 백준 12887 · 경로 게임
# https://acmicpc.net/problem/12887
from collections import deque 

# 상, 하, 좌, 우
dr = [-1,1, 0, 0]
dc = [0, 0, -1, 1]

def solution(m, top, bottom): 
    # 두 줄의 점의 개수를 세기 
    cnt = 0 
    for elem in top: 
        if elem == '.':
            cnt += 1 
    for elem in bottom: 
        if elem == '.':
            cnt += 1 
    
    # 출발점 
    # (행, 열, 밟은칸)
    q = deque()
    visited = set()

    if top[0] == '.':
        q.append((0, 0, 1))
        visited.add((0, 0))
        
    if bottom[0] == '.':
        q.append((1, 0, 1))
        visited.add((1, 0))
       
    while (q):
        r, c, step = q.popleft()
        
        if c == m - 1:
            cnt -= step 
            return cnt 
        
        for dir in range(4):
            nr = r + dr[dir]
            nc = c + dc[dir]

            if nr < 0 or nr >= 2 or nc < 0 or nc >= m: 
                continue 
            
            if nr == 0 and top[nc] == '#': 
                continue 
            if nr == 1 and  bottom[nc] == '#': 
                continue 
            if (nr, nc) in visited:
                continue
            visited.add((nr, nc))
            q.append((nr, nc, step + 1))
        


if __name__ == "__main__":
    # m : 열의 개수 
    m = int(input()) 

    # 격자 두 줄 읽기 
    top = input() 
    bottom = input() 

    answer = solution(m, top, bottom)
    print(answer)


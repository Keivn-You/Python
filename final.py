import pygame
import random

# 常數定義
WIDTH, HEIGHT = 800, 600
CELL_SIZE = 5
ROWS, COLS = HEIGHT // CELL_SIZE, WIDTH // CELL_SIZE
ROUND = 1

# 初始化Pygame
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT + 70))  # 調整視窗高度給按鈕空間
pygame.display.set_caption("World of GOBLIN")

# 定義顏色
BLACK = (0, 0, 0)
# 角色
GOBLIN = (31, 130, 23)
MEGA_GOBLIN = (43, 61, 45)
ELF_MALE = (70, 135, 186)
ELF_FEMALE = (130, 70, 186)
BRAVE = (170, 150, 26)
# 地形
GROUND = (150, 118, 70)
FOREST = (110, 199, 76)
# cave : 75 <= row <=100; 10 <= col <= 50 
CAVE = (65, 65, 70)

# 展示
def display(w, map):
    for i in range(ROWS + 2):
        for j in range(COLS + 2):
            # I 人 => 紅色
            if w[i][j] == 1:
                color = GOBLIN
            # E 人 => 綠色
            elif w[i][j] == 2:
                color = MEGA_GOBLIN
            elif w[i][j] == 3:
                color = ELF_FEMALE
            elif w[i][j] == 4:
                color = ELF_MALE
            elif w[i][j] == 5:
                color = BRAVE
            # 沒有人 => 黑色
            elif w[i][j] == 0:
                if map[i][j] == 1:
                    color = GROUND
                elif map[i][j] == 2:
                    color = FOREST
                elif map[i][j] == 3:
                    color = CAVE
            pygame.draw.rect(screen, color, (j * CELL_SIZE, i * CELL_SIZE, CELL_SIZE, CELL_SIZE))

def count(w, x_pos, y_pos):
    if w[x_pos][y_pos] == 1 and (75 <= x_pos <= 100 and 10 <= y_pos <= 50):
        goblin_num = sum(1 for i in [-1, 0, 1] for j in [-1, 0, 1] if ((i, j) != (0, 0) and w[x_pos+i][y_pos+j] == 1 and (75 <= i <= 100 and 10 <= j <= 50)))
    elif w[x_pos][y_pos] == 1:
        goblin_num = sum(1 for i in [-1, 0, 1] for j in [-1, 0, 1] if ((i, j) != (0, 0) and w[x_pos+i][y_pos+j] == 1))
    elf_male_num = sum(1 for i in [-1, 0, 1] for j in [-1, 0, 1] if ((i, j) != (0, 0) and w[x_pos+i][y_pos+j] == 4))
    elf_female_num = sum(1 for i in [-1, 0, 1] for j in [-1, 0, 1] if ((i, j) != (0, 0) and w[x_pos+i][y_pos+j] == 3))
    brave_num = sum(1 for i in [-1, 0, 1] for j in [-1, 0, 1] if ((i, j) != (0, 0) and w[x_pos+i][y_pos+j] == 5))
    mega_goblin_num = sum(1 for i in [-1, 0, 1] for j in [-1, 0, 1] if ((i, j) != (0, 0) and w[x_pos+i][y_pos+j] == 2))
    return goblin_num, mega_goblin_num, elf_female_num, elf_male_num, brave_num

# 按照規則生成每一代
def generation(w, m):
    # 複製 w 到 nw
    nw = [[w[i][j] for j in range(COLS + 2)] for i in range(ROWS + 2)]
    
    # Goblin
    if 

    for i in range(1, ROWS + 1):
        for j in range(1, COLS + 1):
            
            
    return nw

# Goblin 行為
def goblin(w, m):
    nw = [[w[i][j] for j in range(COLS + 2)] for i in range(ROWS + 2)]
    for i in range(1, ROWS + 1):
        for j in range(1, COLS + 1):
            num = list(count(w, i, j))
            if w[i][j] == 1:
                if num[0] > 5:  # 周圍5個哥布林 > 進化
                    nw[i][j] = 2
                elif num[2]:    # 遇到女精靈 > 死亡
                    nw[i][j] = 0
                elif (num[3] or num[4]) and not (num[0] or num[1]):
                    nw[i][j] = 0
            elif w[i][j] == 2:
                if not (num[0] or num[1]):
                    nw[i][j] = 1
            
def elf(w, m):
    nw = [[w[i][j] for j in range(COLS + 2)] for i in range(ROWS + 2)]
    for i in range(1, ROWS + 1):
        for j in range(1, COLS + 1):
            num = list(count(w, i, j))
            # 精靈遇到勇者直接死
            if num[4] and (w[i][j] == 2 or w[i][j] == 3):
                nw[i][j] = 0
            
            

def brave(w, m):
    nw = [[w[i][j] for j in range(COLS + 2)] for i in range(ROWS + 2)]
    # 檢查地圖上是否有勇者
    is_brave_exit = False
    for i in range(1, ROWS + 1):
        for j in range(1, COLS + 1):
            if w[i][j] == 4:
                is_brave_exit = True
                break
        if is_brave_exit:
            break
    # 沒有則隨機重生在山洞以外的地方
    while not is_brave_exit:
        x = random.randint(1, ROWS+1)
        y = random.randint(1, COLS+1)
        if m[x][y] !=3 and w[x][y] == 0:
            nw[x][y] = 5
            is_brave_exit = True
        
    for i in range(1, ROWS + 1):
        for j in range(1, COLS + 1):
            num = list(count(w, i, j))
            if num[1]:  # 遇到進化哥布林 > 死亡
                nw[i][j] = 0

def main():
    # 設置初始世界中所有細胞為死亡狀態
    world = [[0 for _ in range(COLS + 2)] for _ in range(ROWS + 2)]
    map = [[1 for _ in range(COLS + 2)] for _ in range(ROWS + 2)]
    
    # 地圖
    for i in range(ROWS+2):
        for j in range(COLS+2):
            if(75 <= i <= 100 and 10 <= j <= 50):
                map[i][j] = 3
            elif(i >= 15):
                map[i][j] = 2

    # 確認是否還在設定階段
    setting_mode = True

    # 變數設定
    clock = pygame.time.Clock()
    running = True
    round = 0
    
    ROLE_KEY_MAPPING = {
        pygame.K_a: 1,
        pygame.K_b: 3,
        pygame.K_c: 4,
        pygame.K_d: 5,
    }
    role = 0
    filling = True
    delete = True
    while running:
        
        # 判斷所有可能的事件(利用在pygame裡每個事件不同的type屬性判斷)
        for event in pygame.event.get():
            if event.type == pygame.QUIT: # 離開
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key in ROLE_KEY_MAPPING:
                    role = ROLE_KEY_MAPPING[event.key]
                    print(role)
                elif event.key == pygame.K_RETURN:
                    setting_mode = False
                    print("enter\n")

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                filling = True
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
                delete = True
            if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                filling = False
            if event.type == pygame.MOUSEBUTTONUP and event.button == 3:
                delete = False

            if event.type == pygame.MOUSEMOTION and (filling or delete):
                mx, my = event.pos
                grid_x, grid_y = mx // CELL_SIZE, my // CELL_SIZE
                if (1 <= grid_x and grid_x < COLS + 1) and (1 <= grid_y and grid_y < ROWS + 1):
                    if filling:
                        world[grid_y][grid_x] = role
                    elif delete:
                        world[grid_y][grid_x] = 0
                    
        screen.fill(BLACK) # 每一幀都重新畫一遍視窗，避免有殘留圖像。
        display(world, map)
        pygame.display.flip() # 更新視窗

        # 結束設定階段，開始演算每一代圖形
        if not setting_mode:
            if round < ROUND:
                world = generation(world, map)
                round += 1
            else:
                running = False

        clock.tick(5)  # 控制更新速度
        
if __name__ == "__main__":
    main()

import pygame
import random

# 常數定義
WIDTH, HEIGHT = 800, 600
CELL_SIZE = 10
ROWS, COLS = HEIGHT // CELL_SIZE, WIDTH // CELL_SIZE
ROUND = 150

# 初始化Pygame
pygame.init()
screen = pygame.display.set_mode((WIDTH + 20, HEIGHT + 70))  # 調整視窗高度給按鈕空間
pygame.display.set_caption("World of MBTI")

# 定義顏色
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BUTTON = (100,149,237)
HOVER_COLOR = (42,82,190)

# 展示
def display(w):
    for i in range(ROWS + 2):
        for j in range(COLS + 2):
            # I 人 => 紅色
            if w[i][j] == 1:
                color = RED
            # E 人 => 綠色
            elif w[i][j] == 2:
                color = GREEN
            # 沒有人 => 黑色
            else: 
                color = BLACK
            pygame.draw.rect(screen, color, (j * CELL_SIZE, i * CELL_SIZE, CELL_SIZE, CELL_SIZE))

# 按照規則生成每一代
def generation(w):
    # 複製 w 到 nw
    nw = [[w[i][j] for j in range(COLS + 2)] for i in range(ROWS + 2)]
    
    for i in range(1, ROWS + 1):
        for j in range(1, COLS + 1):
            # 計算周圍I、E人數量
            count_i = sum(1 for x in [-1, 0, 1] for y in [-1, 0, 1] if ((x, y) != (0, 0) and w[i+x][j+y] == 1))
            count_e = sum(1 for x in [-1, 0, 1] for y in [-1, 0, 1] if ((x, y) != (0, 0) and w[i+x][j+y] == 2))
            
            # 康威復活機制
            if w[i][j] == 0 and count_i + count_e == 3:
                nw[i][j] = random.randint(1, 2)
            else:
                # I人轉變&死亡機制
                if w[i][j] == 1 and count_i == 3 and count_e == 0:
                    nw[i][j] = 2
                elif w[i][j] == 1 and (count_i + count_e > 3 or count_e >= 2):
                    nw[i][j] = 0
                # E人轉變與死亡
                if w[i][j] == 2 and count_e == 3 and count_i == 0:
                    nw[i][j] = 1
                elif w[i][j] == 2 and (count_i + count_e < 3 or count_i <= 2):
                    nw[i][j] = 0
    return nw

# 計算I、E人總人口
def population(w):
    count_i = sum(s == 1 for row in w for s in row)
    count_e = sum(s == 2 for row in w for s in row)
    return count_i, count_e

def main():
    # 設置初始世界中所有細胞為死亡狀態
    world = [[0 for _ in range(COLS + 2)] for _ in range(ROWS + 2)]
    
    # 確認是否還在設定階段
    setting_mode = True

    # 按鈕位置和大小(長100高40)
    bx = WIDTH // 2 - 50
    by = HEIGHT + 30
    bw = 100
    bh = 40

    # 變數設定
    clock = pygame.time.Clock()
    running = True
    round = 0

    while running:
        # 獲取鼠標座標以及確認是否在按鈕上
        mx, my = pygame.mouse.get_pos()
        button_hover = (bx <= mx and mx <= bx + bw) and (by <= my <= by + bh)
        
        # 判斷所有可能的事件(利用在pygame裡每個事件不同的type屬性判斷)
        for event in pygame.event.get():
            if event.type == pygame.QUIT: # 離開
                end_i, end_e = population(world) #　結束演算後計算總人數
                print(f"At the end : I = {end_i}, E = {end_e}")
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN: # 當滑鼠按下時
                if setting_mode and button_hover: # 點擊按鈕結束設定
                    ori_i, ori_e = population(world)
                    print(f"At the begining : I = {ori_i}, E = {ori_e}") # 計算第一代人數
                    setting_mode = False
                elif setting_mode: # 設定I、E人
                    grid_x, grid_y = mx // CELL_SIZE, my // CELL_SIZE
                    if (1 <= grid_x and grid_x < COLS + 1) and (1 <= grid_y and grid_y < ROWS + 1):
                        if event.button == 1:
                            world[grid_y][grid_x] = 1  # 點左鍵設為I人
                        elif event.button == 3:
                            world[grid_y][grid_x] = 2  # 點右鍵設為E人

        screen.fill(BLACK) # 每一幀都重新畫一遍視窗，避免有殘留圖像。
        display(world)
        
        if setting_mode: # 如果還在設定階段的話繪製按鈕，根據是否按下按鈕變換顏色
            if button_hover: 
                color = HOVER_COLOR
            else:
                color = BUTTON
            pygame.draw.rect(screen, color, (bx, by, bw, bh)) # 畫出按鈕的背景顏色
            # 設定字體樣式
            text = "START"
            font = pygame.font.Font(None, 36)
            text_surface = font.render(text, True, BLACK) # 把START變成一個可以顯示的surface
            text_rect = text_surface.get_rect(center=(bx + bw // 2, by + bh // 2)) # 利用get_rect讓START以按鈕正中央對齊(Rect物件)
            screen.blit(text_surface, text_rect) # 畫出START
        
        pygame.display.flip() # 更新視窗

        # 結束設定階段，開始演算每一代圖形
        if not setting_mode:
            if round < ROUND:
                world = generation(world)
                round += 1
            else:
                end_i, end_e = population(world) #　結束演算後計算總人數
                print(f"At the end : I = {end_i}, E = {end_e}")
                running = False

        clock.tick(5)  # 控制更新速度

    pygame.quit()

if __name__ == "__main__":
    main()

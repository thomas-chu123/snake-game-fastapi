#!/usr/bin/env python3
"""
FastAPI 貪吃蛇遊戲
基於 WebSockets 的即時貪吃蛇遊戲
"""

from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import asyncio
import random
import json
from typing import Dict, List, Tuple
import logging

# 配置日誌
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="FastAPI 貪吃蛇遊戲", description="基於 WebSockets 的即時貪吃蛇遊戲")
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

# 遊戲常量
GRID_WIDTH = 20
GRID_HEIGHT = 15
SPEED = 0.1  # 秒

# 遊戲狀態
class GameState:
    def __init__(self):
        self.snake: List[Tuple[int, int]] = [(10, 7)]  # 蛇頭在中央
        self.direction = (1, 0)  # 向右移動
        self.food: Tuple[int, int] = self.generate_food()
        self.score = 0
        self.game_over = False
        self.speed = SPEED

    def generate_food(self) -> Tuple[int, int]:
        """生成食物位置"""
        while True:
            food = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
            if food not in self.snake:
                return food

    def move_snake(self):
        """移動蛇"""
        if self.game_over:
            return

        head_x, head_y = self.snake[0]
        new_head = (head_x + self.direction[0], head_y + self.direction[1])

        # 檢查是否撞牆
        if (new_head[0] < 0 or new_head[0] >= GRID_WIDTH or 
            new_head[1] < 0 or new_head[1] >= GRID_HEIGHT):
            self.game_over = True
            return

        # 檢查是否撞到自己
        if new_head in self.snake:
            self.game_over = True
            return

        self.snake.insert(0, new_head)

        # 檢查是否吃到食物
        if new_head == self.food:
            self.score += 10
            self.food = self.generate_food()
            # 每5分增加速度
            if self.score % 50 == 0:
                self.speed = max(0.02, self.speed - 0.01)
        else:
            self.snake.pop()

    def update_direction(self, new_direction: Tuple[int, int]):
        """更新移動方向（避免反向移動）"""
        # 不允許反向移動
        if (new_direction[0] * -1, new_direction[1] * -1) != self.direction:
            self.direction = new_direction

    def reset_game(self):
        """重置遊戲"""
        self.snake = [(10, 7)]
        self.direction = (1, 0)
        self.food = self.generate_food()
        self.score = 0
        self.game_over = False
        self.speed = SPEED

# 玩家對應的遊戲狀態
players: Dict[str, GameState] = {}

@app.get("/", response_class=HTMLResponse)
async def get(request: Request):
    """首頁"""
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/game", response_class=HTMLResponse)
async def game_page(request: Request):
    """遊戲頁面"""
    return templates.TemplateResponse("game.html", {"request": request})

@app.websocket("/ws/{player_id}")
async def websocket_endpoint(websocket: WebSocket, player_id: str):
    """WebSocket 連線"""
    await websocket.accept()
    
    # 初始化玩家遊戲狀態
    players[player_id] = GameState()
    
    try:
        while True:
            # 接收玩家輸入
            data = await websocket.receive_text()
            try:
                input_data = json.loads(data)
                direction_map = {
                    'up': (0, -1),
                    'down': (0, 1),
                    'left': (-1, 0),
                    'right': (1, 0)
                }
                if input_data.get('action') == 'move' and input_data.get('direction') in direction_map:
                    players[player_id].update_direction(direction_map[input_data['direction']])
            except json.JSONDecodeError:
                pass

            # 移動蛇
            players[player_id].move_snake()
            
            # 創建遊戲狀態更新
            game_state = {
                'snake': players[player_id].snake,
                'food': players[player_id].food,
                'score': players[player_id].score,
                'game_over': players[player_id].game_over,
                'speed': players[player_id].speed
            }
            
            # 傳送遊戲状态到客戶端
            await websocket.send_text(json.dumps(game_state))
            
            # 等待下一次更新
            await asyncio.sleep(players[player_id].speed)
            
    except WebSocketDisconnect:
        logger.info(f"玩家 {player_id} 斷開連線")
        if player_id in players:
            del players[player_id]
    except Exception as e:
        logger.error(f"WebSocket 錯誤 {player_id}: {e}")
        if player_id in players:
            del players[player_id]

@app.get("/api/score/{player_id}")
async def get_score(player_id: str):
    """取得玩家分數"""
    if player_id in players:
        return {"score": players[player_id].score}
    return {"score": 0}

@app.post("/api/reset/{player_id}")
async def reset_game(player_id: str):
    """重置遊戲"""
    if player_id in players:
        players[player_id].reset_game()
    return {"status": "success"}

# 錯誤處理
@app.exception_handler(404)
async def not_found_handler(request: Request, exc):
    return templates.TemplateResponse("404.html", {"request": request}, status_code=404)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
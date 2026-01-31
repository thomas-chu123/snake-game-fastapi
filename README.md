# FastAPI 貪吃蛇遊戲

一個基於 FastAPI 和 WebSocket 的即時貪吃蛇遊戲，支持網頁端播放。

## 功能特色

- 🎮 即時遊戲體驗（使用 WebSocket）
- 🎯 簡單易用的鍵盤控制
- 📊 分數追蹤和遊戲狀態顯示
- 🚀 Docker 支援，容易部署
- 🌐 響應式網頁設計

## 遊戲規則

- 使用方向鍵控制蛇的移動
- 吃到紅色食物獲得分數
- 碰到牆壁或自己的身體遊戲結束
- 分數越高，蛇移動越快

## 運行方式

### 方法 1：直接運行（需要 Python 環境）

```bash
# 安裝依賴
pip install -r requirements.txt

# 運行應用程式
python main.py
```

### 方法 2：使用 Docker

```bash
# 构建 Docker 映像
docker build -t snake-game .

# 執行容器
docker run -p 8000:8000 snake-game
```

## 遊戲操作

1. 點擊「開始遊戲」
2. 使用方向鍵控制蛇的移動
3. 吃掉紅色食物獲得分數
4. 避免碰到牆壁或自己的身體

## 項目結構

```
.
├── main.py           # FastAPI 應用主程式
├── requirements.txt  # Python 依賴套件
├── Dockerfile        # Docker 映像設定
├── README.md         # 文件
├── templates/        # HTML 模板
│   ├── index.html    # 首頁
│   ├── game.html     # 遊戲頁面
│   └── 404.html      # 404 錯誤頁面
└── static/           # 靜態資源（CSS、JS）
```

## 開發和部署

這個項目預設運行在 `http://localhost:8000`，遊戲畫面可以在瀏覽器中直接體驗。

## 未來改進

- 添加音效
- 提供多種遊戲難度
- 支援多玩家功能
- 添加排行榜
- 優化遊戲速度控制
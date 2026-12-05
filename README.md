# 🎮 AI Arcade Hub

> **Nền tảng Web mô phỏng, thi đấu và đánh giá hiệu năng các thuật toán Trí tuệ Nhân tạo (AI) thông qua 5 tựa game kinh điển kết hợp Dashboard Telemetry trực quan.**

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-Frontend-3178C6?logo=typescript&logoColor=white)
![Vite](https://img.shields.io/badge/Vite-Bundler-646CFF?logo=vite&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-MLP%20%26%20ML-F7931E?logo=scikitlearn&logoColor=white)
![Render](https://img.shields.io/badge/Backend-Render-46E3B7?logo=render&logoColor=black)
![Vercel](https://img.shields.io/badge/Frontend-Vercel-000000?logo=vercel&logoColor=white)

---

## 📌 Giới thiệu tổng quan

**AI Arcade Hub** (Team 5) là dự án ứng dụng web Full-Stack cho phép người dùng vừa **trải nghiệm trực tiếp** (Người vs AI hoặc xem AI vs AI), vừa **quan sát và phân tích số liệu thực nghiệm** của nhiều nhóm thuật toán Trí tuệ Nhân tạo khác nhau trên cùng một giao diện Cyberpunk thống nhất:

* **Tìm kiếm đối kháng (Adversarial Search):** Minimax & Cắt tỉa Alpha-Beta (Chess, Connect 4), Monte Carlo Tree Search — MCTS / UCB1 (Connect 4).
* **Tìm kiếm xác suất (Stochastic Search):** Expectimax (2048).
* **Học có giám sát (Supervised Learning / Neural Network):** Mạng nơ-ron đa lớp MLPRegressor đánh giá thế cờ theo lô (Chess).
* **Học tăng cường (Reinforcement Learning):** Tabular Q-Learning (Snake).
* **Tính toán tiến hóa (Neuroevolution):** Mạng nơ-ron kết hợp Giải thuật Di truyền — Genetic Algorithm (Flappy Bird).

### 🔗 Liên kết triển khai
* **GitHub Repository:** https://github.com/VuTriDung/ai_games_project
* **Backend API (Render):** https://ai-games-project-wkyu.onrender.com (Health check: [`/health`](https://ai-games-project-wkyu.onrender.com/health))
* **Frontend (Vercel):** Triển khai từ thư mục `frontend/` trên Vercel

---

## 🕹️ Các mô-đun Game & Thuật toán AI

| Game | Chế độ chơi | Thuật toán AI | Nguồn xử lý |
| :--- | :--- | :--- | :--- |
| **♟️ AI Chess Battle** | Người vs AI Đen, AI Trắng vs AI Đen | **Trắng:** Stockfish Engine (UCI, depth 2, có fallback Minimax + Alpha-Beta)<br>**Đen:** Mạng nơ-ron đa lớp `MLPRegressor` (đánh giá ma trận 64 ô theo batch, nhìn trước 2 ply) | `src/ai_white.py`, `src/ai_black.py`, `data/black_brain.pkl` |
| **🐍 AI Snake (RL)** | AI tự chơi & tối ưu điểm | **Tabular Q-Learning** với vector trạng thái 11-bit tương đối (nguy hiểm 3 hướng, hướng di chuyển 4 bit, vị trí táo 4 bit) | `server.py`, `train_snake.py`, `data/snake_brain.pkl` |
| **🔴 Connect 4** | Người vs Minimax, Người vs MCTS, AI vs AI | **AI Đỏ:** Minimax + Alpha-Beta Pruning (depth 6, heuristic chuỗi 2/3/4 quân)<br>**AI Vàng:** Monte Carlo Tree Search (UCT/UCB1, mặc định 600 iterations) | `server.py`, `frontend/src/games/connect4.ts` |
| **🦅 Flappy Bird AI** | Quần thể 100 cá thể tự tiến hóa | **Neuroevolution (Genetic Algorithm + Neural Net 6 trọng số):** chọn lọc tinh hoa (Elitism 20%) + đột biến phân phối chuẩn Gauss (`mutationRate = 0.15`), tự lưu/tải bộ trọng số tốt nhất | `frontend/src/games/flappy.ts`, `src/ai_flappy.py`, `data/flappy_model.json` |
| **🧩 Game 2048** | Chơi thủ công (phím mũi tên) & Auto Solve | **Expectimax Search (depth 3):** luân phiên Max Node (4 hướng đi) và Chance Node (ô mới 2 với xác suất 0.9, ô 4 với xác suất 0.1), hàm lượng giá dựa trên ô trống, độ mượt, tính đơn điệu và phần thưởng góc | `src/ai_2048.py`, `frontend/src/games/game2048.ts` |
| **📊 AI Telemetry** | Dashboard theo dõi & phân tích | Tổng hợp chỉ số thắng/thua/hòa, thời gian suy luận, phân bố nguyên nhân chết, lịch sử tiến hóa theo thế hệ, tỷ lệ đạt ô 1024/2048/4096 qua **Chart.js** và lưu trữ bền vững trên backend | `frontend/src/dashboard.ts`, `data/telemetry_db.json` |

---

## 🏗️ Kiến trúc hệ thống

```mermaid
flowchart LR
    subgraph Client["Frontend (Vercel / Vite + TypeScript)"]
        UI["AI Arcade Hub UI\n(HTML5 Canvas, Chessground, Chart.js)"]
        Games["Game Modules\nchess | snake | connect4 | flappy | 2048"]
        Dash["Telemetry Dashboard\ndashboard.ts"]
        UI --> Games
        UI --> Dash
    end

    subgraph Server["Backend API (Render / FastAPI + Uvicorn)"]
        API["server.py\nREST Endpoints + CORS + Async Lock"]
        ChessAI["src/ai_white.py (Stockfish / Minimax)\nsrc/ai_black.py (MLP Batch)"]
        C4AI["Minimax Alpha-Beta & MCTS\n(server.py)"]
        G2048["src/ai_2048.py\n(Expectimax)"]
        FlappyStore["src/ai_flappy.py\n(Model Persistence)"]
        API --> ChessAI
        API --> C4AI
        API --> G2048
        API --> FlappyStore
    end

    subgraph Storage["Models & Data (data/)"]
        Pkl["black_brain.pkl\nsnake_brain.pkl"]
        Json["flappy_model.json\ntelemetry_db.json"]
        SF["stockfish_linux.zip / stockfish.zip"]
    end

    Games -- "HTTP JSON (fetch)" --> API
    Dash -- "GET/POST /api/telemetry" --> API
    ChessAI --> Pkl
    ChessAI --> SF
    API --> Pkl
    FlappyStore --> Json
    API --> Json
```

---

## 🛠️ Công nghệ sử dụng

| Thành phần | Công nghệ / Thư viện |
| :--- | :--- |
| **Backend** | Python, FastAPI, Uvicorn, Pydantic |
| **AI / Machine Learning** | `python-chess`, Stockfish (UCI), `scikit-learn` (`MLPRegressor`), `numpy`, `pandas`, `joblib`, `scipy` |
| **Frontend** | TypeScript, Vite 8, HTML5 Canvas, `chess.js`, `chessground`, Chart.js |
| **Desktop Prototype (phụ trợ)** | `pygame` (Connect 4 desktop standalone) |
| **Triển khai (Deployment)** | Render (Backend Web Service), Vercel (Frontend Static/Vite) |

---

## 📂 Cấu trúc thư mục

```text
ai_games_project/
├── server.py                      # FastAPI backend server chứa toàn bộ REST API & thuật toán Connect 4
├── requirements.txt               # Danh sách thư viện Python cho backend
├── train_model.py                 # Script huấn luyện mạng MLP cho AI Cờ vua Đen (đọc từ data/chess_games.csv)
├── train_snake.py                 # Script huấn luyện Q-Table cho AI Rắn săn mồi
├── connect4_with_ai.py            # Bản Connect 4 Desktop (Pygame): Người vs AI
├── ai_vs_ai_connect4.py           # Bản Connect 4 Desktop (Pygame): AI vs AI
├── stockfish.zip                  # Gói nén Stockfish cho Windows (tự giải nén khi chạy)
├── stockfish_linux.zip            # Gói nén Stockfish cho Linux/Render (tự giải nén khi chạy)
│
├── src/                           # Các mô-đun xử lý AI của Backend
│   ├── ai_white.py                # AI Cờ vua Trắng (Stockfish tự bung zip + fallback Minimax Alpha-Beta)
│   ├── ai_black.py                # AI Cờ vua Đen (MLPRegressor + Batch Processing)
│   ├── ai_2048.py                 # Thuật toán Expectimax cho 2048
│   └── ai_flappy.py               # Mô hình mạng nơ-ron & lưu/tải trọng số Flappy Bird
│
├── data/                          # Mô hình đã huấn luyện và dữ liệu thống kê
│   ├── black_brain.pkl            # Mô hình MLPRegressor đã huấn luyện cho Cờ vua Đen
│   ├── snake_brain.pkl            # Bảng Q-Table đã huấn luyện cho Snake
│   ├── flappy_model.json          # Trọng số & kỷ lục tốt nhất của Flappy Bird GA
│   ├── telemetry_db.json          # Cơ sở dữ liệu JSON lưu thống kê tổng hợp của 5 game
│   └── README.md                  # Hướng dẫn vị trí đặt chess_games.csv khi cần train lại
│
├── tools/
│   └── selfplay_connect4.py       # Công cụ chạy tự đấu Connect 4 hàng loạt (sinh file JSONL)
│
└── frontend/                      # Ứng dụng Web Vite + TypeScript
    ├── index.html                 # Giao diện chính AI Arcade Hub (Hub, 5 Game Views, Telemetry Dashboard)
    ├── package.json               # Cấu hình dependencies & scripts (dev, build, preview)
    ├── tsconfig.json              # Cấu hình TypeScript
    └── src/
        ├── main.ts                # Router chuyển view & cấu hình API_BASE_URL
        ├── dashboard.ts           # Quản lý số liệu Telemetry & vẽ biểu đồ Chart.js
        ├── style.css              # Giao diện Cyberpunk Neon
        └── games/
            ├── chess.ts           # Logic giao diện & gọi API Cờ vua (Chessground + chess.js)
            ├── snake.ts           # Canvas & vòng lặp gọi API Q-Learning cho Snake
            ├── connect4.ts        # Canvas, animation thả quân & gọi API Minimax/MCTS
            ├── flappy.ts          # Môi trường giả lập & tiến hóa quần thể Flappy Bird GA
            └── game2048.ts        # Logic trò chơi 2048 & chế độ Auto Solve Expectimax
```

---

## 📡 Tài liệu REST API

Base URL cục bộ: `http://localhost:8000`  
Base URL production: `https://ai-games-project-wkyu.onrender.com`

| Method | Endpoint | Mô tả | Payload mẫu |
| :--- | :--- | :--- | :--- |
| `GET` | `/` hoặc `/health` | Kiểm tra trạng thái hoạt động của server | — |
| `POST` | `/play_ai` | Tính nước đi tiếp theo cho AI Cờ vua (`white` hoặc `black`) | `{"fen": "<FEN>", "ai_color": "black"}` |
| `POST` | `/play_snake` | Tra cứu Q-Table để trả về hướng đi tiếp theo cho Snake | `{"state_vector": [0,0,0,0,1,0,0,0,1,0,0], "current_dir": {"x": 1, "y": 0}}` |
| `POST` | `/play_2048` | Chạy Expectimax trả về hướng trượt (`up`/`down`/`left`/`right`) | `{"grid": [[2,0,0,0],[0,2,0,0],[0,0,0,0],[0,0,0,0]]}` |
| `POST` | `/play_connect4/minimax` | Chọn cột đánh tối ưu cho Connect 4 bằng Minimax Alpha-Beta | `{"board": [[0,...]], "ai_player": 2, "depth": 6}` |
| `POST` | `/play_connect4/mcts` | Chọn cột đánh tối ưu cho Connect 4 bằng MCTS (UCT) | `{"board": [[0,...]], "ai_player": 2, "iterations": 600}` |
| `POST` | `/api/connect4/log` | Ghi thêm lịch sử ván đấu Connect 4 vào `data/connect4_selfplay.jsonl` | `{"moves": [3,3,4], "winner": 1}` |
| `GET` | `/api/flappy/model` | Lấy trọng số, thế hệ và điểm kỷ lục của Flappy Bird AI | — |
| `POST` | `/api/flappy/model` | Lưu trọng số & kỷ lục mới của Flappy Bird AI | `{"weights": [...], "generation": 10, "best_score": 500, "all_time_best": 1200}` |
| `GET` | `/api/telemetry` | Lấy toàn bộ dữ liệu thống kê cho Dashboard | — |
| `POST` | `/api/telemetry` | Cập nhật dữ liệu thống kê (có khóa bất đồng bộ `asyncio.Lock`) | JSON đối tượng `realStats` |
| `GET` | `/api/stats` | Trả về metadata số ván/tập đã huấn luyện (nếu có file meta) | — |

---

## 🚀 Hướng dẫn cài đặt và chạy cục bộ (Local)

### Yêu cầu môi trường
* **Python 3.11+** (khuyến nghị tạo môi trường ảo `venv`)
* **Node.js 18+** và **npm**

### Bước 1: Clone dự án
```bash
git clone https://github.com/VuTriDung/ai_games_project.git
cd ai_games_project
```

### Bước 2: Chạy Backend (FastAPI - Cổng `8000`)

**Trên Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\pip.exe install -r requirements.txt
.\venv\Scripts\python.exe -m uvicorn server:app --reload --port 8000
```

**Trên macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn server:app --reload --port 8000
```

> Khi chạy lần đầu ở chế độ Cờ vua (AI Trắng), `src/ai_white.py` sẽ tự động giải nén `stockfish.zip` (Windows) hoặc `stockfish_linux.zip` (Linux) vào thư mục gốc dự án.

### Bước 3: Chạy Frontend (Vite - Cổng `5173`)
Mở một cửa sổ Terminal thứ hai:
```bash
cd frontend
npm install
npm run dev
```

Truy cập trình duyệt tại **http://localhost:5173**.  
Khi chạy trên `localhost` hoặc `127.0.0.1`, Frontend sẽ tự động kết nối tới `http://localhost:8000` (hoặc tùy chỉnh bằng biến môi trường `VITE_API_BASE_URL` trong `frontend/.env`).

---

## 🧪 Huấn luyện lại mô hình & Công cụ phụ trợ (Tùy chọn)

Các mô hình đã được huấn luyện sẵn trong thư mục `data/`, nên bạn **không cần train lại** để chạy web. Nếu muốn tự huấn luyện lại hoặc thử nghiệm thêm:

1. **Huấn luyện lại AI Cờ vua Đen (MLPRegressor):**
   * Tải bộ dữ liệu `chess_games.csv` đặt vào thư mục `data/` (xem `data/README.md`).
   * Chạy:
     ```bash
     python train_model.py
     ```
2. **Huấn luyện lại AI Rắn săn mồi (Q-Learning):**
   ```bash
   python train_snake.py
   ```
3. **Sinh dữ liệu tự đấu Connect 4 (Minimax vs MCTS):**
   ```bash
   python tools/selfplay_connect4.py --games 200 --pair minimax_mcts --depth 6 --iters 400
   ```
4. **Chạy bản Connect 4 Desktop (Pygame):**
   ```bash
   pip install pygame
   python connect4_with_ai.py      # Người vs AI
   python ai_vs_ai_connect4.py     # AI vs AI
   ```

---

## ☁️ Hướng dẫn Deploy (Render & Vercel)

### 1. Deploy Backend lên Render
* **Root Directory:** `.` (thư mục gốc repo)
* **Build Command:** `pip install -r requirements.txt`
* **Start Command:** `uvicorn server:app --host 0.0.0.0 --port $PORT`
* **Health Check Path:** `/health`

### 2. Deploy Frontend lên Vercel
* **Root Directory:** `frontend`
* **Build Command:** `npm run build`
* **Output Directory:** `dist`
* **Environment Variable (tùy chọn):** `VITE_API_BASE_URL=https://ai-games-project-wkyu.onrender.com` (nếu không cấu hình, `frontend/src/main.ts` mặc định dùng URL Render này trên môi trường production).

> **Lưu ý khi dùng gói Render Free:**
> * Server sẽ tự tạm ngủ sau 15 phút không có truy cập; request đầu tiên sau khi ngủ có thể mất 30–50 giây để khởi động lại.
> * Các file JSON (`data/telemetry_db.json`, `data/flappy_model.json`) lưu trên ổ đĩa tạm của container nên sẽ quay về trạng thái ban đầu của repo mỗi khi redeploy hoặc restart container.

---

## 👥 Nhóm phát triển

Dự án được xây dựng bởi **Team 5** (Môn Trí tuệ Nhân tạo — UTH).

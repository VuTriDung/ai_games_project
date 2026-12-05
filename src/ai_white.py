import chess
import chess.engine
import os
import platform
import stat
import random
import threading
import zipfile
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# TỰ ĐỘNG NHẬN DIỆN HỆ ĐIỀU HÀNH (LUÔN DÙNG ĐƯỜNG DẪN TUYỆT ĐỐI TỪ THƯ MỤC GỐC DỰ ÁN)
if platform.system() == "Windows":
    STOCKFISH_PATH = BASE_DIR / "stockfish.exe"
    STOCKFISH_ZIP_CANDIDATES = [
        BASE_DIR / "stockfish.zip",
        BASE_DIR / "stockfish.exe.zip",
    ]
else:
    STOCKFISH_PATH = BASE_DIR / "stockfish_linux"
    STOCKFISH_ZIP_CANDIDATES = [
        BASE_DIR / "stockfish_linux.zip",
    ]

_extract_lock = threading.Lock()

PIECE_VALUES = {
    chess.PAWN: 100,
    chess.KNIGHT: 320,
    chess.BISHOP: 330,
    chess.ROOK: 500,
    chess.QUEEN: 900,
    chess.KING: 20000,
}


def _evaluate_board_white(board: chess.Board) -> int:
    if board.is_checkmate():
        return -100000 if board.turn == chess.WHITE else 100000
    if board.is_stalemate() or board.is_insufficient_material():
        return 0
    score = 0
    for piece_type, value in PIECE_VALUES.items():
        score += len(board.pieces(piece_type, chess.WHITE)) * value
        score -= len(board.pieces(piece_type, chess.BLACK)) * value
    return score


def _minimax_alpha_beta(
    board: chess.Board, depth: int, alpha: int, beta: int, maximizing: bool
) -> int:
    if depth == 0 or board.is_game_over():
        return _evaluate_board_white(board)

    if maximizing:
        best = -10**9
        for move in board.legal_moves:
            board.push(move)
            val = _minimax_alpha_beta(board, depth - 1, alpha, beta, False)
            board.pop()
            if val > best:
                best = val
            if best > alpha:
                alpha = best
            if alpha >= beta:
                break
        return best
    else:
        best = 10**9
        for move in board.legal_moves:
            board.push(move)
            val = _minimax_alpha_beta(board, depth - 1, alpha, beta, True)
            board.pop()
            if val < best:
                best = val
            if best < beta:
                beta = best
            if alpha >= beta:
                break
        return best


def _fallback_minimax_white(board: chess.Board, depth: int = 2):
    legal_moves = list(board.legal_moves)
    if not legal_moves:
        return None
    random.shuffle(legal_moves)
    best_move = legal_moves[0]
    best_score = -10**9
    alpha = -10**9
    beta = 10**9
    for move in legal_moves:
        board.push(move)
        score = _minimax_alpha_beta(board, depth - 1, alpha, beta, False)
        board.pop()
        if score > best_score:
            best_score = score
            best_move = move
        if score > alpha:
            alpha = score
    return best_move


def _ensure_stockfish_binary() -> bool:
    if STOCKFISH_PATH.exists():
        return True

    with _extract_lock:
        if STOCKFISH_PATH.exists():
            return True

        for zip_path in STOCKFISH_ZIP_CANDIDATES:
            if zip_path.exists():
                print(f"[*] Đang tự động giải nén {zip_path} vào {BASE_DIR}...")
                with zipfile.ZipFile(zip_path, "r") as zip_ref:
                    zip_ref.extractall(BASE_DIR)
                if STOCKFISH_PATH.exists():
                    return True

        print(f"CẢNH BÁO: Không tìm thấy file {STOCKFISH_PATH} hay file Zip!")
        return False


def get_best_move_white(board):
    legal_moves = list(board.legal_moves)
    if not legal_moves:
        return None

    if not _ensure_stockfish_binary():
        return _fallback_minimax_white(board, depth=2)

    engine = None
    try:
        # --- CẤP QUYỀN THỰC THI CHO LINUX (RENDER) ---
        if platform.system() != "Windows":
            st = os.stat(STOCKFISH_PATH)
            os.chmod(STOCKFISH_PATH, st.st_mode | stat.S_IEXEC)

        # --- GỌI ENGINE ---
        engine = chess.engine.SimpleEngine.popen_uci(str(STOCKFISH_PATH))

        # Hạn chế sức mạnh
        engine.configure({"Skill Level": 0})

        # Giới hạn độ sâu xuống 2 để nhường AI Đen
        result = engine.play(board, chess.engine.Limit(depth=2))
        return result.move
    except Exception as e:
        print(f"CẢNH BÁO: Lỗi chạy Stockfish ({e}), chuyển sang Minimax Alpha-Beta fallback.")
        return _fallback_minimax_white(board, depth=2)
    finally:
        if engine is not None:
            try:
                engine.quit()
            except Exception:
                pass

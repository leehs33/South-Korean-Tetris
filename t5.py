# [5단계] 메인 앱 (t5.py)
import streamlit as st
import time
import os
import sys

# 현재 디렉토리를 경로에 추가하여 모듈 임포트 보장
sys.path.append(os.path.dirname(__file__))

import streamlit.components.v1 as components
from t1 import COLUMNS, ROWS
from t2 import get_random_piece
from t3 import check_collision, lock_piece, hard_drop
from t4 import draw_game_surface, draw_next_piece

st.set_page_config(page_title="Tetris", layout="centered")

def init():
    if 'grid' not in st.session_state: st.session_state.grid = [[(0,0,0) for _ in range(COLUMNS)] for _ in range(ROWS)]
    if 'current_piece' not in st.session_state: st.session_state.current_piece = get_random_piece()
    if 'next_piece' not in st.session_state: st.session_state.next_piece = get_random_piece()
    if 'score' not in st.session_state: st.session_state.score = 0
    if 'game_over' not in st.session_state: st.session_state.game_over = False
    if 'last_update' not in st.session_state: st.session_state.last_update = time.time()

init()
st.title("🕹️ Simple Tetris")

@st.fragment(run_every=0.5)
def game():
    if not st.session_state.game_over:
        now = time.time()
        if now - st.session_state.last_update > 0.8:
            if not check_collision(st.session_state.current_piece, st.session_state.grid, adj_y=1):
                st.session_state.current_piece.y += 1
            else: lock_piece(st.session_state.current_piece, st.session_state.grid)
            st.session_state.last_update = now

    c1, c2 = st.columns([2, 1])
    with c2:
        st.image(draw_next_piece())
        st.metric("Score", st.session_state.score)
        if st.session_state.game_over:
            st.error("GAME OVER")
            if st.button("Restart"):
                for k in ["grid", "current_piece", "next_piece", "score", "game_over", "last_update"]:
                    if k in st.session_state: del st.session_state[k]
                st.rerun()

    with c1:
        st.image(draw_game_surface())
        bc1, bc2, bc3, bc4, bc5 = st.columns(5)
        if not st.session_state.game_over:
            p, g = st.session_state.current_piece, st.session_state.grid
            if bc1.button("⬅️"):
                if not check_collision(p, g, adj_x=-1): p.x -= 1
            if bc2.button("🔄"):
                orig = p.shape
                p.rotate()
                if check_collision(p, g): p.shape = orig
            if bc3.button("➡️"):
                if not check_collision(p, g, adj_x=1): p.x += 1
            if bc4.button("⬇️"):
                if not check_collision(p, g, adj_y=1): p.y += 1
            if bc5.button("⏬"): hard_drop()

game()

components.html(
    """
    <script>
    const d = window.parent.document;
    d.addEventListener('keydown', e => {
        let l = null;
        if (e.key === 'ArrowLeft') l = '⬅️';
        else if (e.key === 'ArrowUp') l = '🔄';
        else if (e.key === 'ArrowRight') l = '➡️';
        else if (e.key === 'ArrowDown') l = '⬇️';
        else if (e.key === ' ') { e.preventDefault(); l = '⏬'; }
        if (l) {
            const b = Array.from(d.querySelectorAll('button')).find(x => x.innerText.includes(l));
            if (b) b.click();
        }
    });
    </script>
    """, height=0
)
st.markdown("<style>.stImage > img { border: 2px solid #555; border-radius: 8px; } button { width: 100%; }</style>", unsafe_allow_html=True)

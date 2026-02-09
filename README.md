# 🎮 South Korean Tetris (Pygame on Streamlit)

Streamlit 환경에서 Pygame 엔진을 활용하여 구현된 **단계별 학습용 테트리스 프로젝트**입니다. 
웹 브라우저에서 실행되면서도 부드러운 조작감을 제공하며, 코드가 기능별로 분리되어 있어 학습 및 유지보수에 최적화되어 있습니다.

---

## ✨ 핵심 특징
- **Step-by-Step Architecture**: 초기화부터 렌더링, 제어까지 5단계로 파일이 분리되어 로직 이해가 쉽습니다.
- **Streamlit + Pygame 하이브리드**: Pygame의 강력한 렌더링 성능과 Streamlit의 편리한 웹 UI를 결합했습니다.
- **Smooth Keyboard Control**: JavaScript Bridge를 통해 브라우저 방향키 입력을 즉각적으로 반영합니다.
- **Session State Management**: 페이지 새로고침 시에도 게임 상태가 안정적으로 유지됩니다.

---

## 🚀 시작하기

### 📝 요구 사항
- Python 3.8 이상
- `streamlit`, `pygame`, `numpy` 라이브러리

### ⚙️ 설치 및 실행
```bash
# 1. 저장소 클론
git clone https://github.com/leehs33/South-Korean-Tetris.git
cd South-Korean-Tetris

# 2. 필수 라이브러리 설치
pip install streamlit pygame numpy

# 3. 게임 실행
streamlit run t5.py
```

---

## 📁 프로젝트 구조 (암호화된 파일명)
각 파일은 개발 지침서의 순서에 따라 설계되었습니다.

| 파일명 | 기능 설명 | 주요 로직 |
| :--- | :--- | :--- |
| **`t1.py`** | **설정 및 상수** | 그리드 크기, 블록 색상, 모양 정의 |
| **`t2.py`** | **블록 객체** | 테트리미노 클래스 및 회전 로직 |
| **`t3.py`** | **게임 엔진** | 충돌 감지, 라인 클리어, 물리 연산 |
| **`t4.py`** | **렌더러** | Pygame Surface를 통한 프레임 생성 |
| **`t5.py`** | **메인 시스템** | 세션 관리, 키보드 이벤트, 최종 통합 |

---

## ⌨️ 게임 조작 방법
게임을 시작한 후 화면을 한 번 클릭하면 키보드 조작이 더 원활합니다.

- **`←` `→`**: 블록 좌우 이동
- **`↑`**: 블록 시계방향 회전
- **`↓`**: 블록 소프트 드롭 (한 칸 아래로)
- **`Space`**: 하드 드롭 (즉시 바닥으로)

---

## 🛠️ 기술 사양 (Advanced)
- **Rendering**: `pygame.surfarray`를 사용하여 Pygame 화면을 RGB 배열로 변환 후 `st.image`로 출력.
- **Auto-Loop**: `st.fragment(run_every=0.5)`를 활용하여 페이지 부하 없이 게임 루프 구현.
- **Event Handling**: `components.html`을 통한 JS 이벤트 리스너가 브라우저 입력을 Streamlit 버튼 이벤트를 포워딩.

---
**Author**: [leehs33](https://github.com/leehs33)  
**License**: MIT License

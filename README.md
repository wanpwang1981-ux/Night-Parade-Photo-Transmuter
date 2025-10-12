# 百鬼夜行照片修改器 (Night Parade Photo Transmuter)

歡迎來到「百鬼夜行照片修改器」專案！這是一個創新的 AI 影像處理工具，旨在將您照片中的人物轉化為日本傳統「百鬼夜行」中的妖怪。本專案結合了先進的電腦視覺與生成式 AI 技術，提供一個從人物偵測、移除到風格化圖像生成的完整流程。

## 專案目標

- **自動化人物處理**：自動偵測並標記照片中的人物，並使用內容感知填充技術將其從背景中無縫移除。
- **智慧提示詞生成**：為每個被移除的人物建立獨特的、符合「百鬼夜行」風格的提示詞 (Prompt)。
- **高品質圖像生成**：利用 AI 模型根據提示詞在原圖位置生成風格化的妖怪圖像。
- **專業 AI 審核流程**：建立一套由多個 AI 角色組成的審核系統，確保圖像品質、風格一致性與創意性。
- **易於使用的介面**：提供一個簡單的前端介面，讓使用者可以輕鬆上傳照片、預覽結果並下載最終成品。

## 安裝指南

您可以選擇使用 Conda、UV 或 Docker 來設定與執行本專案。

---

### 1. 本地安裝 (使用 Conda)

Conda 是一個開源的套件管理與環境管理系統，特別適合管理複雜的資料科學專案。

**步驟：**

1.  **複製專案庫**：
    ```bash
    git clone <repository-url>
    cd Night-Parade-Photo-Transmuter
    ```

2.  **建立並啟用 Conda 環境**：
    ```bash
    conda create --name night_parade python=3.10 -y
    conda activate night_parade
    ```

3.  **安裝相依套件**：
    ```bash
    pip install -r backend/requirements.txt
    ```

---

### 2. 本地安裝 (使用 UV)

UV 是由 Astral 公司開發的一款極速 Python 套件安裝與解析工具，可作為 `pip` 和 `venv` 的高效替代品。

**步驟：**

1.  **安裝 UV** (如果您尚未安裝)：
    ```bash
    # macOS / Linux
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```
    (Windows 使用者請參考 [UV 官方文件](https://github.com/astral-sh/uv))

2.  **複製專案庫**：
    ```bash
    git clone <repository-url>
    cd Night-Parade-Photo-Transmuter
    ```

3.  **使用 UV 建立虛擬環境並安裝套件**：
    ```bash
    # 建立名為 .venv 的虛擬環境
    uv venv
    # 啟用環境 (macOS / Linux)
    source .venv/bin/activate
    # 安裝相依套件
    uv pip install -r backend/requirements.txt
    ```

---

### 3. 遠端部署 (使用 Docker)

Docker 允許您將應用程式及其所有相依性打包到一個標準化的容器中，確保在任何環境中都能一致地運行。

**步驟：**

1.  **複製專案庫**：
    ```bash
    git clone <repository-url>
    cd Night-Parade-Photo-Transmuter
    ```

2.  **建置 Docker 映像檔**：
    ```bash
    docker build -t night-parade-transmuter .
    ```

3.  **執行 Docker 容器**：
    ```bash
    docker run -p 8000:8000 night-parade-transmuter
    ```
    這將在背景啟動容器，並將容器的 8000 埠映射到主機的 8000 埠。

## 操作說明

無論您使用哪種安裝方式，啟動應用程式的步驟都非常相似。

1.  **啟動後端伺服器**：
    -   如果您是**本地安裝** (Conda/UV)，請確保您已啟用虛擬環境，然後在專案根目錄下執行：
        ```bash
        # 進入後端目錄
        cd backend
        # 啟動 Uvicorn 伺服器
        uvicorn main:app --host 0.0.0.0 --port 8000
        ```
    -   如果您使用 **Docker**，伺服器在 `docker run` 指令後會自動啟動。

2.  **開啟前端介面**：
    -   打開您的網頁瀏覽器，並訪問：
        ```
        http://localhost:8000
        ```

3.  **使用應用程式**：
    -   點擊「Choose File」按鈕，選擇一張您想要處理的圖片。
    -   點擊「開始轉換」按鈕。
    -   稍待片刻，下方的「處理流程與結果」視窗將會顯示後端回傳的 JSON 資料，其中包含了模擬的偵測結果和生成的提示詞。

## 系統架構概覽

本專案採用前後端分離的架構：
-   **後端 (Backend)**：使用 **FastAPI** 框架，負責處理 API 請求、調度 AI 影像處理流程，並提供前端靜態檔案。
-   **前端 (Frontend)**：使用純 **HTML、CSS 和 JavaScript**，提供一個簡單易用的使用者介面。
-   **AI 核心 (Pipeline)**：後端的 `pipeline.py` 模組中定義了影像處理的所有核心邏輯（目前為佔位符）。

更詳細的架構說明，請參閱 `SYSTEM_DESIGN.md` 文件。
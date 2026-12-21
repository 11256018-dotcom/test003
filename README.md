# Dev Toolkit：GitHub Pull Request 練習

3 位成員各完成一個小工具。每人只改自己的 2 個檔案，因此不會互相衝突。

## 環境建置
需要 Python 3.10 以上與 Git。

```bash
git clone <你的 repo 網址>
cd <repo 資料夾>

python -m venv venv
# macOS / Linux
source venv/bin/activate
# Windows PowerShell
venv\Scripts\Activate.ps1

pip install -r requirements.txt
python manage.py runserver
```
開啟 http://127.0.0.1:8000/ 。本專案不需要執行 `migrate`。

## 任務分配

### Member A：字數統計器
- 網址：`/tools/word-counter/`
- 只能修改：`toolkit/views/member_a.py`、`toolkit/templates/toolkit/member_a.html`
- 規格：以 **POST** 表單接收多行文字，顯示
  - 字元數（含空白）與字元數（不含任何空白字元）
  - 單字數（以空白分隔即可）與行數
  - 送出後保留原輸入；空白輸入顯示提示訊息

### Member B：單位換算器
- 網址：`/tools/unit-converter/`
- 只能修改：`toolkit/views/member_b.py`、`toolkit/templates/toolkit/member_b.html`
- 規格：以 **GET** 表單接收數值與換算類型，支援
  - 公里 ↔ 英里（1 英里 = 1.609344 公里）
  - 攝氏 ↔ 華氏
  - 結果顯示到小數第 2 位並保留輸入；非數字輸入顯示錯誤訊息

### Member C：密碼產生器
- 網址：`/tools/password-generator/`
- 只能修改：`toolkit/views/member_c.py`、`toolkit/templates/toolkit/member_c.html`
- 規格：以 **POST** 表單設定長度（8–64）並勾選小寫、大寫、數字、符號
  - 使用內建 `secrets` 模組產生密碼
  - 每個勾選的類型至少出現 1 個字元
  - 未勾選任何類型或長度不合法時顯示錯誤訊息

**共同提示：** POST 表單要加 `{% csrf_token %}`；使用者輸入一律要驗證。

## Git 與 Pull Request 步驟
以下以 Member A 為例，B、C 請把 `a` 換成 `b`、`c`。

1. 更新 `main` 並開分支
   ```bash
   git switch main
   git pull
   git switch -c feat/member-a
   ```
2. 開發並在瀏覽器測試
3. 確認只改了自己的 2 個檔案
   ```bash
   git status
   git diff
   ```
4. Commit
   ```bash
   git add toolkit/views/member_a.py toolkit/templates/toolkit/member_a.html
   git commit -m "feat: add word counter"
   ```
5. Push
   ```bash
   git push -u origin feat/member-a
   ```
6. 在 GitHub 按 **Compare & pull request**，base 選 `main`、compare 選 `feat/member-a`。說明寫上做了什麼、如何測試，並指定 Reviewer。
7. Review：建議 A 審 B、B 審 C、C 審 A。到 **Files changed** 確認只有 2 個檔案。需要修改時，在同一分支 commit 再 push，PR 會自動更新。
8. 通過後按 **Merge pull request**，再更新本機
   ```bash
   git switch main
   git pull
   ```

## 維護者：第一次上傳
先在 GitHub 建立**空的** repo（不要勾選新增 README），再執行：
```bash
git init -b main
git add .
git commit -m "chore: project template"
git remote add origin <repo 網址>
git push -u origin main
```
接著到 **Settings → Collaborators** 邀請 3 位成員。建議替 `main` 設定保護規則，要求透過 PR 並至少 1 人核准（私有 repo 是否可用視 GitHub 方案而定）。

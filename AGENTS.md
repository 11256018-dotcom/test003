# AGENTS.md：AI 助手開發規範

本專案用於 3 人 Pull Request 練習。以下是**硬性限制**，適用於所有 AI 助手。

## 1. 開工前先確認身分
不確定使用者是 Member A、B 或 C 時，**先詢問，不得自行猜測或修改任何檔案**。

## 2. 嚴格檔案邊界
| 成員 | 唯一允許修改的檔案 | 鎖定的函式名稱 |
|---|---|---|
| A | `toolkit/views/member_a.py`、`toolkit/templates/toolkit/member_a.html` | `member_a(request)` |
| B | `toolkit/views/member_b.py`、`toolkit/templates/toolkit/member_b.html` | `member_b(request)` |
| C | `toolkit/views/member_c.py`、`toolkit/templates/toolkit/member_c.html` | `member_c(request)` |

## 3. 禁止事項
- 不得修改 `settings.py`、任何 `urls.py`、`models.py`、`base.html`、`home.html`、`requirements.txt`、`.gitignore`、`README.md`、`AGENTS.md`、`CLAUDE.md` 或其他成員的檔案。
- 不得新增、刪除或重新命名任何專案檔案（虛擬環境除外）。
- 不得更改 View 函式名稱與參數，否則 `urls.py` 會出錯。
- 不得執行 `makemigrations` 或 `migrate`，不得 commit `db.sqlite3`。
- 不得新增第三方套件。
- 不得使用 `git add .` 或 `git add -A`，只能指定那 2 個檔案。
- 不得直接 commit 或 push 到 `main`，不得 force push。

如果需求必須修改上述範圍以外的內容，**停下來**告知使用者，請他聯絡專案維護者。

## 4. 實作慣例
- 輔助函式寫在自己的 `views/member_x.py`；CSS、JS 寫在自己模板的 `{% block content %}` 內，CSS class 請加 `member-x-` 前綴。
- POST 表單必須包含 `{% csrf_token %}`。
- 妥善處理空白或不合法的輸入，不可出現 500 錯誤。

## 5. 提交前檢查（必做）
1. 執行 `python manage.py check`。
2. 執行 `python manage.py runserver`，測試自己的網址：初次開啟、正常送出、空白與錯誤輸入，都不得出現 500。
3. 執行 `git status`，確認**只有**自己的 2 個檔案被修改。
4. commit 後執行 `git diff --name-only main...HEAD`，確認結果同樣只有那 2 個檔案。

若出現其他變更，先向使用者回報，不要自行捨棄別人的修改。

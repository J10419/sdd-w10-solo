# 校園失物招領系統

這是一個以 SQLite 儲存資料的失物招領範例。程式將資料存取、服務規則、語句解析與介面分層，並提供不需要外部 AI 金鑰的自動檢查。

## 檢查

在專案根目錄執行：

```bash
python run_checks.py
```

`run_checks.py` 會執行 `tests/` 中的檢查，並確認沒有殘留衝突標記或跨層依賴。連上遠端儲存庫後，可執行 `python check_w10.py` 檢查分支整合、標籤及合併紀錄。

## 整合流程

- 變更在獨立分支完成，透過 Pull Request 合併至 `main`。
- 合併 Pull Request 時使用 merge commit，保留分支與衝突解決紀錄。
- `v1` 與 `v2` 標籤標示整合檢查通過的版本。

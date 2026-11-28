"""確認眼鏡類別可用於登記與查詢。"""

import ai_parser
import service
from checklib import check, new_db
from config import CATEGORIES


db = new_db()
check("0A-r2 眼鏡列入類別清單", "眼鏡" in CATEGORIES, True)
result = service.report_found(db, "眼鏡", "圖書館")
check("0A-r2 可以登記眼鏡", result["ok"], True)
check("0A-r2 可以查詢眼鏡", len(service.search(db, "眼鏡")["data"]["items"]), 1)
check("0A-r2 語句解析接受眼鏡",
      ai_parser.parse_reply("登記|眼鏡|圖書館", "我撿到眼鏡")["category"], "眼鏡")

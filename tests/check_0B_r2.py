"""確認錢包類別可用於登記與查詢。"""

import ai_parser
import service
from checklib import check, new_db
from config import CATEGORIES


db = new_db()
check("0B-r2 錢包列入類別清單", "錢包" in CATEGORIES, True)
result = service.report_found(db, "錢包", "餐廳")
check("0B-r2 可以登記錢包", result["ok"], True)
check("0B-r2 可以查詢錢包", len(service.search(db, "錢包")["data"]["items"]), 1)
check("0B-r2 語句解析接受錢包",
      ai_parser.parse_reply("登記|錢包|餐廳", "我撿到錢包")["category"], "錢包")

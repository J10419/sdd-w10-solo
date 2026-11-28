"""確認停車場地點可用於登記與查詢。"""

import ai_parser
import service
from checklib import check, new_db
from config import LOCATIONS


db = new_db()
check("0B-r3 停車場列入地點清單", "停車場" in LOCATIONS, True)
result = service.report_found(db, "雨傘", "停車場")
check("0B-r3 可以登記停車場拾獲物品", result["ok"], True)
check("0B-r3 可以查詢停車場拾獲物品", len(service.search(db, location="停車場")["data"]["items"]), 1)
check("0B-r3 語句解析接受停車場",
      ai_parser.parse_reply("登記|雨傘|停車場", "我在停車場撿到雨傘")["location"], "停車場")

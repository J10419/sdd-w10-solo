"""確認宿舍地點可用於登記與查詢。"""

import ai_parser
import service
from checklib import check, new_db
from config import LOCATIONS


db = new_db()
check("0A-r3 宿舍列入地點清單", "宿舍" in LOCATIONS, True)
result = service.report_found(db, "雨傘", "宿舍")
check("0A-r3 可以登記宿舍拾獲物品", result["ok"], True)
check("0A-r3 可以查詢宿舍拾獲物品", len(service.search(db, location="宿舍")["data"]["items"]), 1)
check("0A-r3 語句解析接受宿舍",
      ai_parser.parse_reply("登記|雨傘|宿舍", "我在宿舍撿到雨傘")["location"], "宿舍")

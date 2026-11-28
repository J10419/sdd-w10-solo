"""確認分類統計會區分待認領與已認領物品。"""

import repository
import service
from checklib import check, new_db


db = new_db()
empty = {row["類別"]: row for row in service.stats(db)["data"]["rows"]}
check("0A-r1 空類別仍列出已認領欄位", empty["雨傘"]["已認領"], 0)

first = service.report_found(db, "雨傘", "圖書館")["data"]["id"]
service.report_found(db, "雨傘", "教室")
service.report_found(db, "水壺", "餐廳")
repository.mark_claimed(db, first, "測試者")
rows = {row["類別"]: row for row in service.stats(db)["data"]["rows"]}
check("0A-r1 雨傘計入已認領件數", rows["雨傘"],
      {"類別": "雨傘", "總件數": 2, "待認領": 1, "已認領": 1})
check("0A-r1 其他類別的已認領件數維持零", rows["水壺"]["已認領"], 0)

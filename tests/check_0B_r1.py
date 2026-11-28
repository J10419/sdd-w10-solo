"""確認拾獲物品描述的 50 字上限。"""

import repository
import service
from checklib import check, new_db


db = new_db()
within_limit = service.report_found(db, "雨傘", "圖書館", "雨" * 50)
check("0B-r1 描述 50 字可登記", within_limit["ok"], True)
check("0B-r1 50 字描述完整保存",
      repository.get_item(db, within_limit["data"]["id"])["description"], "雨" * 50)

too_long = service.report_found(db, "水壺", "餐廳", "水" * 51)
check("0B-r1 描述 51 字被拒絕", too_long["ok"], False)
check("0B-r1 被拒絕的物品未寫入資料庫", len(repository.find_items(db)), 1)

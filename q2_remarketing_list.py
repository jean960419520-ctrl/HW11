
# 作業編號：HW11
# 姓名：林芸溱
# 學號：D1485067
# 第2題：再行銷邀請名單

# 共用學號輸入設定
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)

print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

# 原始資料
BUDGET = 100 + S
MAX_SENDS = 3

candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET//2, "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET//2, "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1, "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET+1, "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET-BUDGET//2, "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0, "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1, "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0, "unsubscribed": False},
]

print("預算", BUDGET, "人數上限", MAX_SENDS)

for number, person in enumerate(candidates, start=1):
    print(number, person)

# 依序執行測試一與測試二
for test_name, MAX_SENDS in [("測試一", 3), ("測試二", 4)]:

    print()
    print("學號", student_id, test_name,
          "預算", BUDGET, "人數上限", MAX_SENDS)

    # 每組測試重新初始化
    remaining = BUDGET
    sent_ids = []
    i = 0
    checked = 0

    while i < len(candidates):

        # 達到人數上限即停止
        if len(sent_ids) >= MAX_SENDS:
            break

        person = candidates[i]

        # 更新索引及檢查筆數
        i += 1
        checked += 1

        # 判斷是否重複
        if person["id"] in sent_ids:
            print(person["id"], "重複",
                  "剩餘預算", remaining,
                  "成功人數", len(sent_ids))
            continue

        # 判斷是否退訂
        if person["unsubscribed"]:
            print(person["id"], "已退訂",
                  "剩餘預算", remaining,
                  "成功人數", len(sent_ids))
            continue

        # 判斷預算是否足夠
        if person["cost"] > remaining:
            print(person["id"], "預算不足",
                  "剩餘預算", remaining,
                  "成功人數", len(sent_ids))
            continue

        # 成功發送
        remaining -= person["cost"]
        sent_ids.append(person["id"])

        print(person["id"], "已發送",
              "剩餘預算", remaining,
              "成功人數", len(sent_ids))

    # 輸出統計摘要
    print("成功ID清單：", sent_ids)
    print("總花費：", BUDGET - remaining)
    print("剩餘預算：", remaining)
    print("實際檢查筆數：", checked)
    print("未檢查筆數：", len(candidates) - checked)

FILE = "D:\\xiepython\\账本.csv"

while True:
    print("\n1 记一笔 2 看明细 3 分类汇总 4 退出 5 删最后一笔")
    choice = input("选择:")

    if choice == "1":
        date = input("日期:")
        item = input("花在哪:")
        money = input("金额:")
        with open(FILE, "a", encoding="utf-8") as f:
            f.write("{},{},{}\n".format(date, item, money))
        print("已记录")

    elif choice == "2":
        total = 0
        with open(FILE, "r", encoding="utf-8") as f:
            for line in f:
                part = line.strip().split(",")
                print(part[0], part[1], part[2])
                total = total + float(part[2])
        print("合计:", total)

    elif choice == "3":
        www = {}
        with open(FILE, "r", encoding="utf-8") as f:
            for line in f:
                part = line.strip().split(",")
                item = part[1]
                money = float(part[2])
                www[item] = www.get(item, 0) + money
        for k, v in www.items():
            print(k, v)

    elif choice == "5":
        with open(FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()

        if len(lines) == 0:
            print("没有记录")
        else:
            lines.pop()
            with open(FILE, "w", encoding="utf-8") as f:
                for one in lines:
                    f.write(one)
            print("已删除最后一笔")

    elif choice == "4":
        break

    


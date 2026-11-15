#scores.py
scores=input("输入分数：")
parts=scores.split()
hi=float(parts[0])
lo=float(parts[0])
fails=0
total=0
for i in parts:
    total=total+float(i)
    x=float(i)
    if x>hi:
        hi=x
    if x<lo:
        lo=x
    if x<60:
        fails=fails+1
print("门数：{},总分：{:.0f},平均分：{:.2f},最高分：{:.0f},最低分：{:.0f},不及格门数：{}".format(len(parts),total,total/len(parts),hi,lo,fails))

    

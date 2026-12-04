temp = 100
mins = 0
while temp >= 40:
    print("當前溫度:", temp)
    mins += 1
    temp -= 5

print("總共冷卻了", mins, "分鐘")
print("最終溫度:", temp)
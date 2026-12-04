num = int(input("請猜一個整數:"))

while num != 7:
    if num > 7:
        print("太大了")
    else:
        print("太小了")
    num = int(input("請猜一個整數:"))

print("正確!")
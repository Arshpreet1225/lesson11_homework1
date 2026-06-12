num=int(input("enter a number:"))
temp=abs(num)
count=0
if temp==0:
    count=1
else:
    while temp>0:
        count=count+1
        temp=temp//10
    print(f"total digits in {num}:{count}")
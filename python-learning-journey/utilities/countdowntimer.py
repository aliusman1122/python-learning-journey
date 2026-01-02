import time
print("_____________CountDownTimer_______________")
_time =int(input("Enter the time: "))
for counter in range(_time,0,-1):
    second = counter%60
    minutes = int(counter/60)%60
    hours = int(counter/3600)%24
    days = int(counter/3(600*24))
    time.sleep(1)
    print(f"{days} days:{hours:02}:{minutes:02}:{second:02}")
print("TimeUp")
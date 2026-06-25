# I want in this project to do a pomodoro timer
import time

Pomodoro_timer = int(input("Enter The time in seconds "))

for x in range(Pomodoro_timer, 0, -1):
    seconds = x % 60
    minutes = int(x / 60) % 60
    hours = int(x /3600) % 60
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)

print ("Take a rest !")

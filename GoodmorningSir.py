import time
curr_timestamp = time.strftime('%H:%M:%S')
print(curr_timestamp)
hour = int(time.strftime('%H'))
print(hour)
# minute = int(time.strftime('%M'))
# print(minute)
# second= int(time.strftime('%S'))
# print(second)
if(hour>=0 and  hour < 12) :
    print("Good morning sir")
elif(hour >=12 and hour <= 17 ) :
    print("Good afternoon sir")
elif(hour>17 and hour<21) :
    print("Good evening sir")
else :
    print("Good night sir")
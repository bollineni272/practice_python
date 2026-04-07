
import pywhatkit
import datetime
from datetime import datetime
try:
    phone_no = ["+918332809918"]
    message =  "Hello, Hi! Advance Happy New year"  
    now = datetime.now()
    current_time = now.strftime("%H:%M:%S")
    hours, minutes,seconds = current_time.split(":")
    hour = int(hours)
    minute = int(minutes)
    print(minute,"1111111111111")
    # minute += 1
    for i in phone_no:  
        minute += 1      
        print("2222222222222",minute)
        pywhatkit.sendwhatmsg(i,message,hour, minute)
        # pywhatkit.sendwhatmsg(i,message,hour, minute)
        print("Successfully Sent!")
except Exception as e:
    print("An Unexpected Error!", e)
finally:
    print("Message sending procedure is successfully completed ")

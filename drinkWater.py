import time
import win32com.client
from winotify import Notification

speaker = win32com.client.Dispatch("SAPI.SpVoice")
# Wait 5 seconds before showing
time.sleep(5)
voices = speaker.GetVoices()
speaker.Voice = voices.Item(2)
speaker.speak(" ADITYA Drink water")

# Create the notification
toast = Notification(
    app_id="Hydration Reminder",
    title="Drink Water 💧",
    msg="Time to hydrate yourself!",
    duration="long"  # stays ~25 seconds
)



# Show the pop-up
toast.show()

# Keep script alive briefly so notification displays
time.sleep(10)





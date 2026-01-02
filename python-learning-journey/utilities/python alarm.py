import time
import datetime
import pygame
print("**********************************************")
print("          **************************          ")
def alarm(set_time):
    is_running=True
   
    sound="fi ha_ zamil zamil_ janal janal original arabic nasheed english_ arabic_ urdu and turkish subtitles(MP3_160K).mp3"
    while is_running:
        currenttime=datetime.datetime.now().strftime("%H:%M:%S")
        print(currenttime)
        time.sleep(1)
        if currenttime==set_time:
            print("Awake Up...🌄")
            is_running=False
        
            pygame.mixer.init()
            pygame.mixer.music.load(sound)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                time.sleep(1)
            
if __name__=="__main__":
    set_time=input("set the time for alarm (H:M:S): ")
    alarm(set_time)

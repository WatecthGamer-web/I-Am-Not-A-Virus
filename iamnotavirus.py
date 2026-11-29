import os
import time

try:
    import winsound
except ImportError:
    winsound = None

print("You write a '1' at 'Write>' and press to Enter.")

while True:
    write_place = input("Write>")

    if write_place == "1":
        print("CRITICAL ERROR: SYSTEM FAILURE INCOMING >:)")
        
        # Bilgisayar bozuluyormuşçasına çılgın ve rahatsız edici ses efektleri
        if winsound:
            try:
                for _ in range(4):
                    winsound.Beep(250, 100)
                    winsound.Beep(900, 80)
                    winsound.Beep(400, 120)
            except:
                pass
        
        # Aynı anda tam 20 pencere fırlatma döngüsü!
        apps = ["calc", "notepad", "mspaint", "cmd", "powershell", "osk"]
        
        for i in range(20):
            app_to_open = apps[i % len(apps)]
            os.system(f"start {app_to_open}")
            time.sleep(0.04) # Pencereler ardı ardına patlasın diye minik bir gecikme
            
        break

    else:
        print("You must just write a 1!")
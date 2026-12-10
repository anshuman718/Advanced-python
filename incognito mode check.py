# write a program to detect visit to chrome incognito mode and issue a warning message to the user. The program will check if the user is in incognito mode and display a warning message if they are.
import pygetwindow as gw
import pyautogui
import time

def monitor_incognito():
    print("Monitoring Chrome... Press Ctrl+C to stop.")
    
    # Keeps checking the open windows every second
    while True:
        # Get a list of all active windows on the computer
        all_windows = gw.getAllTitles()
        
        for title in all_windows:
            # Check if Google Chrome is open AND contains the word "Incognito"
            if "Google Chrome" in title and "Incognito" in title:
                # Issue a pop-up warning message box to the user
                pyautogui.alert(
                    text="WARNING: Incognito mode detected! Your activity may still be monitored.It is not considered safe.", 
                    title="Security Warning", 
                    button="I Understand"
                )
                
                # Sleep longer after a warning so it doesn't spam the user instantly
                time.sleep(5) 
                break
                
        time.sleep(1)

# Run the monitor
if __name__ == "__main__":
    monitor_incognito()

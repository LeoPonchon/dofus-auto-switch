import time
import pyautogui as pag

target_image = './target.png'
confidence_level = 0.7
check_interval = 1

while True:
    try:
        location = pag.locateOnScreen(target_image, confidence=confidence_level)
    except pag.ImageNotFoundException:
        location = None

    if location:
        print(f"Image détectée : {location}")
        # Simulation d'un seul Alt+Tab
        pag.keyDown('alt')
        pag.press('tab')
        pag.keyUp('alt')
        
        # Délai pour laisser le temps au système de changer de fenêtre
        time.sleep(1)
        
        # Attente de la disparition de l'image
        while True:
            try:
                location = pag.locateOnScreen(target_image, confidence=confidence_level)
            except pag.ImageNotFoundException:
                location = None

            if location:
                print("L'image est toujours présente, attente...")
                time.sleep(check_interval)
            else:
                print("L'image a disparu. Reprise de la recherche...")
                break
    else:
        print("Image non détectée. Nouvelle tentative...")
        time.sleep(check_interval)

import cv2
from cvzone.HandTrackingModule import HandDetector
from time import sleep
# You may need to run: pip install pynput
from pynput.keyboard import Controller, Key

cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)

detector = HandDetector(detectionCon=0.8, maxHands=1)
keyboard = Controller()


class Button():
    def __init__(self, pos, text, size=[45, 45]):
        self.pos = pos
        self.text = text
        self.size = size


keys = [["Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P"],
        ["A", "S", "D", "F", "G", "H", "J", "K", "L", ";"],
        ["Z", "X", "C", "V", "B", "N", "M", ",", ".", "/"]]

buttonList = []
for i in range(len(keys)):
    for j, key in enumerate(keys[i]):
        buttonList.append(Button([55 * j + 20, 55 * i + 20], key))

# Add a backspace button
buttonList.append(Button([55 * 10 + 20, 20], "<-", size=[80, 45]))
# Add a spacebar

def drawAll(img, buttonList):
    overlay = img.copy()
    # Draw the button rectangles on the overlay
    for button in buttonList:
        x, y = button.pos
        w, h = button.size
        cv2.rectangle(overlay, button.pos, (x + w, y + h), (255, 0, 255), cv2.FILLED)

    alpha = 0.5  # Transparency factor
    img = cv2.addWeighted(overlay, alpha, img, 1 - alpha, 0)

    # Draw the text on top of the blended image so it's not transparent
    for button in buttonList:
        x, y = button.pos
        cv2.putText(img, button.text, (x + 10, y + 30), cv2.FONT_HERSHEY_PLAIN, 2, (255, 255, 255), 2)
    return img

while True:
    success, img = cap.read()
    hands, img = detector.findHands(img)
    img = drawAll(img, buttonList)

    if hands:
        hand1 = hands[0]
        lmList = hand1["lmList"]      # List of 21 Landmark points.

        for button in buttonList:
            x, y = button.pos
            w, h = button.size

            # Hover detection with index finger (lmList[8])
            if x < lmList[8][0] < x + w and y < lmList[8][1] < y + h:
                cv2.rectangle(img, button.pos, (x + w, y + h), (175, 0, 175), cv2.FILLED)
                cv2.putText(img, button.text, (x + 10, y + 30),
                            cv2.FONT_HERSHEY_PLAIN, 2, (255, 255, 255), 2)
                # Check for pinch gesture (thumb lmList[4] and index lmList[8])
                length, _, img = detector.findDistance(lmList[4][0:2], lmList[8][0:2], img)

                # When clicked (pinched)
                if length < 30:
                    if button.text == "<-":
                        keyboard.press(Key.backspace)
                    elif button.text == " ":
                        keyboard.press(Key.space)
                    else:
                        keyboard.press(button.text)

                    cv2.rectangle(img, button.pos, (x + w, y + h), (0, 255, 0), cv2.FILLED)
                    cv2.putText(img, button.text, (x + 10, y + 30),
                                cv2.FONT_HERSHEY_PLAIN, 2, (255, 255, 255), 2)
                    sleep(0.3)  # Delay to prevent multiple rapid clicks

    cv2.imshow("Image", img)
    cv2.waitKey(1)

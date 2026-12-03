# EE-105-Final-Project

Audio files from https://theremin.music.uiowa.edu/MISpiano.html <br>
Dynamic_Gestures from https://github.com/ai-forever/dynamic_gestures/blob/main/readme.md

## Set-Up and Downloads
1. Change the jumpers to Module 1 (on board)
2. Turn power to M1 Power (on board)
3. Download “105Project” folder to your home directory (user name one) 
4. Download “PianoPlayer” folder to home directory (user name one)

## Arduino Upload
1. Go in “PianoPlayer” and open “touchpad.ino” in the Arduino IDE
2. Verify and upload code

>From now on, that code will stay uploaded on the board even if you disconnect the Arduino board (until you erase it or upload another program)

3. Make sure to stop the serial monitor if you have it open


## VS Code Set-Up
1. In VSCode, open the folder “dynamic_gestures”
2. In `gesture_piano.py`, change the line that starts with `PORT =` to the port for the Arduino (can find it when you select your board in the Arduino IDE)


## Python Environment
1. Open a new terminal in VSCode (in the menu all the way at the top)
2. If the terminal start doesn’t end with `/dynamic_gestures`, then in the terminal, type:
>`cd ~/105Project/dynamic_gestures`
3. ONLY ONCE: Make the environment for the libraries that HaGRID uses by typing:
>`conda create -n dynamic_gestures python=3.9 -y`
6. Go into the environment by typing:
>`conda activate dynamic_gestures`
7. Install more HaGRID dependencies (instructions on the README.md from the github site) by typing:
>`python -m pip install -r requirements.txt`
8. Also install another one with:
>`python -m pip install pygame pyserial` <br>
    - `pygame` to play our `.wav` files <br>
    - `pyserial` to let Arduino communicate to program via serial port <br>
9. Run the gestures program
10. Run the program in the terminal with:
>`python gesture_piano.py`

## Operation Guide
- S1-S8 play notes C4-C5 by default
- Program works best when all the camera can see is a white background/wall and your hand. ALSO make sure to align your hand to the camera's view (right at the angle where the laptop camera is pointed to and in the middle)
- Commands:
    - Fist or No Gesture = natural note
    - Thumbs Up = sharp
    - Thumbs Down = flat
- The gestures (or no gesture) only modify what file a button plays. Sound only plays when a button is held down
- To stop the camera window, press q while on it


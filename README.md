🗺️ US States Game

A fun interactive game built with Python Turtle and Pandas where you try to guess all 50 U.S. states. Each correct guess is displayed on a U.S. map at its correct location.

🎮 How to Play

Run the game.
A blank U.S. map will appear.
Enter the name of a state in the popup box.
If correct → the state name will be written on the map at its location.
Type Exit anytime to quit — the program will generate a missing_states.csv file with the states you didn’t guess.

📂 Project Structure
US-States-Game/
│── blank_states_img.gif   # U.S. map image used as background
│── 50_states.csv          # CSV with state names and x,y coordinates
│── main.py                # Main game script
│── missing_states.csv     # Auto-generated file with unguessed states
│── README.md              # Project documentation

⚙️ Requirements
Make sure you have Python 3.x installed along with the following libraries:
pip install pandas

(turtle is part of Python’s standard library, no need to install separately.)

▶️ How to Run
python main.py

✨ Features

Interactive guessing using Turtle graphics.
Automatically saves missing states for revision.
Uses Pandas for data handling.
Educational & fun way to learn U.S. geography.

📌 Future Improvements

Add a timer for more challenge.
Show score percentage after finishing.
Option to load maps of other countries.
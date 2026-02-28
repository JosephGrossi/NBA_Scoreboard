NBA SCOREBOARD

This is a real time NBA scoreboard that was built with python and Streamlit. It displays live game scores, team logos, and highlights the leading team in green. The page refreshes every 30 seconds and is optimized for a wide screen display. Only one line needs to be adjusted in order for this to work.
This is my first time using and playing with API, and I am happy with how this came out for a first attempt. I made this with as a passion project as I wish to eventually put this on an LED board to hang up in my room.

Features

-Lives NBA game scores for games on the same day

-Team logos next to scores

-Leading team highlighted in green

-Auto refresh every 30 seconds for live updates

-Suitable layout for full screen or kiosk mode

Tech Stack

-Python 3.14

-Streamlit - web app interface

-Requests- fetched live NBA data from the ESPN API

-Streamlit Autorefresh- automatic score updates


Here is a screenshot of the Scoreboard in action
![img_1.png](img_1.png)

How to Run it:

-Clone the repository

https://github.com/JosephGrossi/NBA_Scoreboard.git
   
Create a virtual environment

"python -m venv .venv"

Activate the virtual enviornment

On Windows use .venv\Scripts\activate

On Mac/Linux use source .venv/bin/activate

Install the dependencies 

pip install -r requirements.txt

Run the app

streamlit run app.py

If fullscreen is desired, press F11 on windows, on MAC press control + command +F



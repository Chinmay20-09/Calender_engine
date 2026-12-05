# Calender Engine

This is a Calender Engine that helps you keep track on how much days are remaining to end of year ie 31st december

I know it sounds illogical but based on psychological study and viral reels. It helps you track how much time is actually passed.

<img width="1920" height="2040" alt="calender" src="https://github.com/user-attachments/assets/4941b52b-85af-41e5-b7bd-c9a328455448" />
## how to run it

step 1: clone the repository
step 2: create a virutal python environment: python -m venv .venv
step 3: download the requirments by:pip install -r requirements.txt
step 4: set environment variable by changing the .env.example to .env
step 5: run the python main file by: python -m main

Voilà!, you got the image showing 365/366 boxes representing days of year, where red boxes are past days,green is current day and empty ones are remaining days.

## copy paste in terminal to set up everything

```powershell
git clone https://github.com/Chinmay20-09/Calender_engine.git
cd Calender_engine
python -m venv .venv
pip install -r requirements.txt
Copy-Item .env.example .env
```

## devnotes

for now we have to manually add the task in task scheduler to automate the process. i suggest creating a new folder and setting (img_path) there so that every new day the current image gets replaced with new image.
Also planning to add auto setting of width and height, for now its manual. I know its annoying but work in progress.

Support the developer and feel free to reachout

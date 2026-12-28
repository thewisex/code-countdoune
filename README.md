# GATE 2027 Live Countdown Wallpaper

This Python program updates the **GNOME desktop wallpaper** every minute with a days/hours/minutes countdown, a **70+ अंक** GATE goal, your three-stage GATE → IIT M.Tech → UPSC CSE / IAS plan, and a Hindi motivation quote that changes every six hours. Each render gets a fresh image URI so GNOME reloads it instead of showing a cached wallpaper. It opens no app window and has no date controls or full-screen mode. It uses Python's standard library and GNOME's `gsettings` command; no pip packages are needed.

The official GATE 2027 schedule lists exam dates from **6 to 21 February 2027**. The CSE paper's individual date has not been announced, so the countdown currently targets **6 February**, the start of the exam period. Once IIT Madras publishes the paper-wise timetable, change `EXAM_START` in `gate_countdown.py` to the CSE date.

## Run

Open Terminal in this folder and run:

```sh
python3 gate_countdown.py
```

This starts the countdown in the background, so you can close Terminal and it will keep updating once a minute. Stop it with:

```sh
python3 gate_countdown.py --stop
```

GNOME also starts it automatically when you sign in. Only one copy can run at a time. The last generated image remains on the desktop after the service stops.

This targets GNOME on Linux and replaces your current desktop wallpaper while running. If it reports that it could not update GNOME, start it from your GNOME Terminal rather than a text console, SSH session, or non-GNOME desktop.

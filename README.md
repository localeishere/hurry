# Disclaimer
> [!WARNING]
> I, localeishere, am not responsible for any damage done to your device, I am also not responsible for any moderation caused by using this program.

# Hurry
Hurry is a Python tool made to increase predictions on Meta Quest VR headsets, leading to laggy movements which in turn makes your controller snap to places.

Hurry works over ADB, meaning you need a free Meta Developer account

Hurry *should* not do any damage to your headset, but it is not guaranteed. Proceed at your own risk.

All tests performed were tested on a Meta Quest 3 128GB.
# Requirements
- A Meta Developers account - https://developers.facebook.com/documentation/development/register
- Python - https://www.python.org/
- A Meta VR headset
- ADB - https://developer.android.com/tools/releases/platform-tools
- A PC

# What refresh rates does my headset support?
- Quest 1: 72
- Quest 2: 72, 80, 90, 120
- Quest Pro: 72, 80, 90
- Quest 3S: 72, 90, 120
- Quest 3: 72-240 #207+ is reported buggy by SideQuest, which I saw flashes of passthrough. but yes, every refresh rate from 72 to 240

# How do I use Hurry?
To run Hurry, simply run main.py with Python.

To use Hurry, input one of the supported refresh rates of your headset, then input the SwapInterval.
SwapInterval is the FPS cap of the headset, so 120hz with a SwapInterval of 2 would cap the FPS to 60fps.
fps = RefreshRate / swapInterval
Any whole number SwapInterval is supported, but it is recommended to use multiples of 2 (2, 4, 6, 8, etc.)

# What swapIntervals should I use?
In the tests directory, find your headset if available, if it isn't available, you can refer to another headsets tests.
(Note: Passing means the controller successfully moved in Gorilla Tag, while failing means it was too laggy, or did not move.)
# How do I contribute?
You can contribute by forking the repository, make changes, and then submit a pull request.
Tests for other headsets are appreciated!

# Mind giving this repository a star?
Hurry was made with usability in mind.
A star could really help the project grow.
<a href="https://gitscore.live/repo-analyzer/localeishere/hurry">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://gitscore.live/api/badge/repo/localeishere/hurry?style=card&theme=dark" />
    <img src="https://gitscore.live/api/badge/repo/localeishere/hurry?style=card" alt="GitScore Repo Score for localeishere/hurry" />
  </picture>
</a>

# Anything extra?
A graph of the refresh rates and their swapIntervals can be found below.
![Desmos graph](./images/graph.png)

# Notes
scrcpy command for low-lag one-eyed view: ./scrcpy/scrcpy -d --display-id=0 --no-audio --no-control --crop=1600:1600:230:300 -m 800 --max-fps=30 -b 2M --video-codec=h265 --print-fps


# Meridian

A self-winding wall clock simulation drawn with 124,362 text characters. Python generates the 41 layers. JavaScript animates the movement, sets the hands to local time and reveals the matching code as the clock assembles.

![Meridian’s assembled clock with Roman numerals, exposed gears and synchronized source code](docs/images/dial.png)

## Start with a double-click

1. Download the project ZIP and extract it.
2. Double-click **Start.html** to open Meridian in a modern browser on Windows, macOS or Linux.

The entire app runs offline. No Python, packages or terminal are required. You can also share just `Start.html`.

## Explore

| Movement | Exploded |
| :---: | :---: |
| ![Gear train, spiral spring and day/night dial with the case removed](docs/images/movement.png) | ![Clock hands, dial, gears and case separated into layers](docs/images/exploded.png) |

- **Dial** shows the assembled clock. **Movement** hides the outer case. **Exploded** separates the layers.
- Drag to rotate, scroll to zoom and double-click to reset the view.
- Press **Wind** to spin the rotor and increase the simulated reserve.
- Replay or scrub the assembly to follow the code. Pause to read a section.

## Development

Use Python 3.10 or newer. All Python dependencies are in the standard library.

- Run `python3 clock.py` and visit [http://127.0.0.1:8765/](http://127.0.0.1:8765/). Stop the server with Ctrl+C.
- After editing the source, run `python3 build.py` to refresh `Start.html`. Include this generated file in commits so GitHub downloads work offline.
- On Windows, replace `python3` with `py`.

## Deploy to Vercel

Import the GitHub repository into Vercel with the project root set to the folder containing `vercel.json`. Choose **Other** for the framework preset and leave the build and output overrides disabled. Deploy when ready.

The included configuration runs `python3 build.py --site` and publishes `dist/index.html`. Each build regenerates the clock from source. Visitors use a static page with no server process or environment variables.

## Files

- `clock.py` generates the gears, spring, rotor, dial and hands and serves the app locally.
- `index.html` renders and projects the particles on Canvas and synchronizes the source panel.
- `motion.js` calculates hand positions and simulates winding.

The mechanical animation is illustrative. The hands use the device clock independently of the simulated power reserve.

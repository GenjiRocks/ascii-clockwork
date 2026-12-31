# Meridian

A self-winding wall clock simulation drawn with 124,362 text characters. Python generates the 41 layers. JavaScript animates the movement, sets the hands to local time and reveals the matching code as the clock assembles.

## Run locally

Use Python 3.10 or newer and a modern web browser. No third-party packages are needed.

1. Download and unzip this project.
2. Open a terminal in the folder containing `clock.py`.
3. Run `python3 clock.py` on macOS or Linux, or `py clock.py` on Windows.
4. Visit [http://127.0.0.1:8765/](http://127.0.0.1:8765/). Keep the terminal open while using the clock. Press Ctrl+C to stop the server.

## Explore

- **Dial** shows the assembled clock. **Movement** hides the outer case. **Exploded** separates the layers.
- Drag to rotate, scroll to zoom and double-click to reset the view.
- Press **Wind** to spin the rotor and increase the simulated reserve.
- Replay or scrub the assembly to follow the code. Pause to read a section.

## Files

- `clock.py` generates the gears, spring, rotor, dial and hands and serves the app locally.
- `index.html` renders and projects the particles on Canvas and synchronizes the source panel.
- `motion.js` calculates hand positions and simulates winding.

The mechanical animation is illustrative. The hands use the device clock independently of the simulated power reserve.
# ascii-clockwork

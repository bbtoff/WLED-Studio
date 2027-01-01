# WLED Studio

[Français](README.md) · **English**

**A single web page, hosted at home, to control, compose and schedule your [WLED](https://github.com/wled/WLED) lamps.**

![Simulated WLED Studio demo](docs/demo-en.webp)

⬇️ [Download the video in better quality (MP4, 5 MB)](https://github.com/bbtoff/WLED-Studio/raw/main/docs/demo-en.mp4)

> **Simulated** demo: the lamps and the Home Assistant values are fictional. Effects are computed by the real WLED engine, embedded in the page.

![English interface](docs/interface-en.jpg)

**The interface is available in English and French.** It follows your browser's language, and the **EN / FR** button at the top of the page switches at any time.

## At a glance

Three tabs are enough, and they all work the same way: what you are looking at on the left, a single panel for every setting on the right.

| Tab | What it is for |
|---|---|
| [Home](#home) | See the room, tap a lamp, and set everything in one place: effect, color, animation, text, information, schedule |
| [Planner](#planner) | Schedule the week with the mouse |
| [Workshop](#workshop) | [GIF Studio](#gif-studio), [Room](#room), [Wiring](#guided-wiring), [Simulator](#panel-simulator), [Sync](#sync), Device and [Home Assistant](#home-assistant) |

## Home

Tap a lamp: its panel asks two questions.

- **What?** An effect, a color, an animation, a text, home information or a preset.
- **When?** Now, with a turn-off after a delay, or every week: the planner reuses what the lamp is showing.

![Animations](docs/animations-en.jpg)

Also there:

- **Search**: type what you want to do, such as "temperature" or "timer", and the right setting opens.
- **Several lamps together**: add them with "Set together with", copy the first one's state, or keep them in sync even with the page closed.
- **Lamp groups**: name a selection (lounge, upstairs…), then find it again in one click. A lamp can be in several groups.
- **Scenes**: one button puts several lamps back in the saved state.
- **Whole home**: all on, all off, turn off later, overall brightness.
- **Effects**: all of WLED's effects as animated thumbnails, with your colors. Search, favorites, sound, palette and 2D filters.
- **Colors**: three colors per segment, whites, temperatures, WLED palettes and custom palettes.
- **Zones**: split the lamp into segments with the mouse, from the lamp's "Zones (segments)" button. "Bring to front" and "Send to back" choose which one you see when two segments overlap, and "Stencil" lets the background show around a text. Mirror, opacity, explained blend modes. "Save in the lamp" brings them back at startup.
- **Presets and playlists**: created, edited and started from the page, stored in the lamp.
- **Timer and transitions**: gradual dimming to fall asleep, style of the change between two effects.

Here, a text sits in front of an effect, with the "Stencil" blend:

![Zones, front and back](docs/zones-en.jpg)

On a phone, the lamp list comes first, then the panel takes the whole screen.

![On a phone](docs/telephone-en.jpg)

## Planner

![Planner](docs/planning-en.jpg)

- Drag a scene, a lamp group or a GIF onto the week, move it, stretch it. Tap a slot to edit it in the panel, next to the week.
- A group, or lamps of your choice: turn on, turn off, a color or an effect, at the brightness you want.
- Set time, sunrise or sunset, several days at once.
- At the end of a slot: lamps off or, if you prefer, back to what they were doing before.
- Run by the server, with the page closed.

## Workshop

Tools to prepare, wire and create.

### Panel simulator

**"What would it look like if I placed my panels like this?"** The simulator answers without connecting anything, with a real WLED effect shown on your layout.

![Panel simulator](docs/simulateur-en.jpg)

- **Up to 18 panels**, from 1 × 1 to 64 × 64 LEDs each, placed in a square, a row, a column or on two rows, then moved one by one with the mouse. Edges snap together.
- **Rotation** by quarter turns, with a double-click. An arrow shows the top of the panel, a green dot its first LED.
- **Before and after setup**: "WLED not set up yet" shows the scrambled image you would see when turning a panel without adapting the configuration. "WLED set up" shows the final result.
- **Cables**: the data path is drawn and its length estimated. "Shorten the cables" looks for the best orientations.
- **Useful figures**: real size in centimeters, number of LEDs, maximum current in white, estimated smoothness, share of the image lost in the gaps.
- **Internal wiring**: starting corner, rows or columns, serpentine or not.
- **Your choice of content**: effect, text, your own image or video, or a letter F to spot a rotation or a mirror.
- **Warnings**: overlapping panels, layouts too big for WLED.
- **Back and forth with the lamp**: start from an existing lamp's layout, then copy the result into Wiring. Nothing is sent without your confirmation.

| Panel turned, WLED not set up yet | Same layout in Wiring |
|---|---|
| ![Before setup](docs/simulateur-avant-en.jpg) | ![Wiring](docs/montage-en.jpg) |

#### Virtual lamps

No hardware at hand? Create a virtual strip (up to 1500 LEDs) or matrix (up to 128 × 128). They are controlled like real lamps, with effects, segments and presets.

### Guided wiring

- Strips and panels described on an animated diagram that follows the data path.
- Chip type, pin, color order, direction, LEDs to skip, several outputs and current limit, each setting with its explanation.
- **Tests on the lamp**: orientation, line alignment, colors, direction and LED count. Say what you see, the page corrects the diagram.
- Warnings: pin used twice, unprotected power supply, too many LEDs on one output.

### Room

![Room](docs/scene-en.jpg)

- Each lamp with its shape: line, TV frame, circle, shelf, spiral, star, heart, matrix, or a path drawn by hand.
- Photo of the room in the background, full screen, real or simulated light.

### GIF Studio

![GIF Studio](docs/studio-gif-en.jpg)

- **50 ready-made animations**, redrawn for the panel size and sorted by type: nature, space, games, fun, holidays, travel and patterns.
- **Images, GIFs and videos**: framing, brightness, contrast, saturation and gamma.
- **GIF search** by format, on GifCities and Wikimedia Commons.
- Scrolling **text** and frame-by-frame **drawing**.
- **Three ways to play**: GIF saved in the lamp, streaming from the page, or streaming from the server, which goes on with the page closed. The GIF in the lamp is the smoothest: streaming goes over Wi-Fi and may stutter. Home animations are kept in the lamp when it allows it.
- **One image across several lamps**, spread according to their place in the room.

### Sync

![Sync](docs/synchro-en.jpg)

- Choose a leader and its followers: the link is kept by the lamps themselves, with the page closed.
- Diagram of the links, summary in plain sentences and warnings about inconsistent settings.
- "Realign" puts all animations back in phase.

### Device

Wi-Fi signal, estimated power use, memory, version, access to WLED's configuration pages.

### Home Assistant

![Home Assistant](docs/home-assistant-en.jpg)

- Tick the time, a temperature or any other sensor: the text appears in the chosen segment and stays up to date, with the page closed.
- **Appearance**: font, single color, gradient or palette, speed, position, trail and letter direction are set for each text, with the preview above.
- An icon, animated or still, can sit next to the text, on the left, on the right or above: 27 drawings included, your own picture or GIF, or a GIF found online. An animated icon is played by the lamp itself, which only reads one GIF at a time. A still icon works with every animation; after a power cut, the server draws it again within about thirty seconds.
- The text can sit in front of the current effect instead of replacing it (WLED 16 or later).
- While Home Assistant restarts, the clock keeps running and the last value stays on display for 15 minutes; it then becomes "--" and comes back on its own.
- The token stays on your server and is never sent back to the page.

To connect Home Assistant:

1. In Home Assistant: your profile › Security › Long-lived access tokens › Create token.
2. In WLED Studio: **Workshop**, then **Home Assistant**: paste the address and the token.
3. In **Home**, tap a lamp, then **Home info** and **Choose the info**.

## Everywhere

- **Automatic detection** of the lamps on the network.
- **Settings shared** between your devices: layout, scenes and planner are on the server.
- **Built-in help**: an explanation for each screen and a "?" next to the settings.
- **Phone**: the page adapts to small screens and installs like an app.

## Install

You need at least one WLED lamp on your local network. Nothing has to be installed in the lamp.

### Unraid

Download [`wled-studio-install.sh`](wled-studio-install.sh), copy it to your server, then run in the Unraid terminal:

```bash
bash wled-studio-install.sh
```

The script creates the container, picks a free port and shows the password. Its messages follow the Unraid language (French or English); to choose, add `en` or `fr` at the end of the command. Run a newer version to update: password, port and settings are kept.

To move an install made by this script to the public Docker image without losing your settings:

```bash
curl -fsSLO https://raw.githubusercontent.com/bbtoff/WLED-Studio/main/outils/passer-a-l-image.sh
bash passer-a-l-image.sh
```

Password, port and networks are kept, settings are backed up first, and the previous container is started again if the new one does not respond.

### Docker image

The public image is `ghcr.io/bbtoff/wled-studio:latest` (amd64 and arm64):

```bash
docker run -d --name wled-studio -p 8788:8080 -v wled-studio:/data \
  -e PASSWORD=a-long-password -e SUBNETS=192.168.1 --restart=unless-stopped ghcr.io/bbtoff/wled-studio:latest
```

### Docker Compose

```bash
git clone https://github.com/bbtoff/WLED-Studio.git
cd WLED-Studio
PASSWORD=a-long-password SUBNETS=192.168.1 docker compose up -d
```

Then open `http://server-address:8788`.

### Python only

Python 3.13 is enough, without any dependency:

```bash
PASSWORD=a-long-password SUBNETS=192.168.1 DATA=./data python app/server.py
```

The page is then on port 8080.

### Settings

| Variable | Role |
|---|---|
| `PASSWORD` | Page password, at least 8 characters |
| `SUBNETS` | First three numbers of the lamps' addresses, separated by commas |
| `PORT` | Listening port, 8080 by default |
| `DATA` | Settings folder, `/data` by default |
| `TZ` | Time zone, for example `America/New_York`; Unraid provides it. Paris time by default |
| `FUSEAU` | Time zone in POSIX format, takes priority over `TZ` |

## Security and privacy

- Everything goes through your server, protected by a password. To reach it from outside, put it behind an HTTPS proxy.
- The server only contacts the Internet for the GIF search: the words you search for are sent to GifCities and Wikimedia Commons. GifCities is not filtered and the rights to its images are unknown.
- No statistics, no account, no mandatory online service.

## Known limits

- WLED's scrolling text shows neither accents nor the ° sign.
- WLED stores this text in the segment name: renaming the segment therefore replaces the text.
- Names coming from the lamp (effects, palettes) stay as WLED provides them.

## Develop

```
app/        the page, the server and the Unraid template
outils/     installer build
tests/      server tests, with a fake lamp and a fake Home Assistant
docs/       presentation images and video
```

```bash
python tests/test_flux.py app              # streaming by the server
python tests/test_gif_planning.py app      # GIF search and planner (Internet required)
python tests/test_home_assistant.py app    # Home Assistant information
python tests/test_icones.py app            # animated icons next to the information
python tests/test_icones_fixes.py app      # still icons and text in front of an effect
python tests/test_style.py app             # font, colors and speed of the texts
python tests/test_equipes.py app           # scheduled lamp groups
python outils/construire.py                # rebuilds wled-studio-install.sh
```

The code is written in French. English texts are in `app/index.html`: `EN` for fixed texts, `EN_MOTIFS` for sentences with variable parts.

The fake lamp listens on port 80 of `127.0.0.x` addresses, which may require administrator rights on Linux.

## License

[EUPL-1.2](LICENSE), like WLED. The page embeds an effects engine compiled to WebAssembly from [WLED 16.1.0](https://github.com/wled/WLED/tree/v16.1.0), © 2016 – present Christian Schwinne and the WLED contributors.

The engine is provided compiled, in `app/index.html`. The effects code is that of WLED 16.1.0, linked above; the small C++ wrapper used to compile it is not in this repository yet.

Independent project, with no official link to WLED or Home Assistant.

<p align="right"><a href="README.md">简体中文</a>　/　<strong>English</strong></p>

<p align="center"><img src="assets/cover.jpg" width="100%" alt="Miniature City Atlas · Three travel covers for Tang County, Baoding and Beijing, rising from paper maps"></p>

<p align="center"><strong>Send your AI assistant the name of your hometown. Get back a miniature map of its streets and the people who use them.</strong></p>
<p align="center"><a href="SKILL.md">Open the skill</a>　 · 　<a href="https://github.com/xiaokangxxs/xiaokangxxs-miniature-city-atlas/archive/refs/heads/main.zip">Download ZIP</a>　 · 　<a href="references/field-notes.md">Field notes</a>　 · 　<a href="references/lettering.md">Lettering</a></p>

## First edition · Leaving Tang County

I started in Tang County, my hometown in Hebei. The tricky part was a single road. Follow the thin line of ink across the paper to the breakfast stall by the lake. At the foot of the hill, it turns into stone steps.

<p align="center">
  <a href="examples/tang-county.png"><img width="32%" src="examples/tang-county.png" alt="Tang County · Steps on Qingdu Mountain lead down to Tangyao Ancient Town by Yaomu Lake"></a>
  <a href="examples/baoding.png"><img width="32%" src="examples/baoding.png" alt="Baoding · The courtyards of the Zhili Governor’s Office and the curved banks of the Ancient Lotus Pond"></a>
  <a href="examples/beijing.png"><img width="32%" src="examples/beijing.png" alt="Beijing · From the Drum Tower towards Jingshan and the Forbidden City"></a>
</p>

<p align="center"><a href="examples/tang-county.png">01　Tang County</a>　 · 　<a href="examples/baoding.png">02　Baoding</a>　 · 　<a href="examples/beijing.png">03　Beijing</a><br><sub>Click a cover for the full image　/　1086 × 1448 px　/　3:4 portrait PNG</sub></p>

## Try your hometown

**Miniature City Atlas is a set of art direction instructions for AI assistants.** Copy the body of [SKILL.md](SKILL.md), written in Chinese, into an assistant that can generate and inspect images. Your next message can be as short as:

```text
Tang County
```

A street, an island or a scenic area works too. The assistant picks landmarks, plans three scenes of everyday life, then makes, typesets and checks a single finished cover. Web access helps verify names, bearings and coordinates. The repository contains no image model and asks for no API key.

<details>
<summary><strong>Install from the command line or import the folder</strong></summary>

With the [Skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add xiaokangxxs/xiaokangxxs-miniature-city-atlas
```

Or [download the ZIP](https://github.com/xiaokangxxs/xiaokangxxs-miniature-city-atlas/archive/refs/heads/main.zip), unpack it and import the folder containing `SKILL.md` into a compatible assistant. If it supports explicit skill names, try:

```text
$xiaokangxxs-miniature-city-atlas Beijing
```

Python is only needed if you want to use the optional [transparent type layer helper](references/lettering.md).

</details>

## A closer look

<p align="center"><img src="assets/details.jpg" width="100%" alt="Details from the three originals: market stalls in Tang County, lotus flowers in Baoding and a board game in Beijing"></p>

**Tang County · Market morning.** Steam rises from a breakfast pot. The vendor next door has a scale in the air. Zoom out to find six walkers climbing the hill.

**Baoding · Lotus season.** Five visitors trace the curve of the Ancient Lotus Pond. One leans over the rail, another stands with hands clasped behind his back.

**Beijing · A game in the shade.** Follow the axis south from the Drum Tower, past Jingshan to the Forbidden City. In a nearby alley, two bicycles pass before the players finish their game.

## Three checks before you share

| Where to look | What to check | Reference |
| :--- | :--- | :--- |
| Hide the title | Recognise the place from one main landmark and one or two supporting features. Check directions and shorelines. | [Field notes and sources](references/field-notes.md) |
| Zoom in | Find three scenes and 15–20 miniature figures. Check that feet and wheels touch the ground, and hands meet objects. | [Figure counts by scene](examples/plates.json) |
| Read the type | Check the Chinese title, English name, coordinates and short local phrase. Fix typos on a separate layer. | [Type layers](examples/layers) · [Lettering helper](references/lettering.md) |

These are AI-generated artworks with compressed distances and terrain. Coordinates are local reference points, not directions. If you spot a mistake in a name, translation or bearing, please [link the image and a local source](https://github.com/xiaokangxxs/xiaokangxxs-miniature-city-atlas/issues/new).

## Star History

[![Recorded GitHub stars for Miniature City Atlas. Open Star History for the interactive chart.](assets/star-history.svg)](https://www.star-history.com/?repos=xiaokangxxs%2Fxiaokangxxs-miniature-city-atlas&type=date)

<sub>The chart shows recorded observations only, starting with a single point. Click it for Star History.　<a href="https://github.com/xiaokangxxs/xiaokangxxs-miniature-city-atlas/stargazers">Stargazers</a>　·　<a href="assets/stars.json">Data</a>　·　<a href="scripts/star_history.py">Manual update</a>: <code>python3 scripts/star_history.py</code></sub>

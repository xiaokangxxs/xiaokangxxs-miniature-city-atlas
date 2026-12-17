<p align="right"><a href="README.md">简体中文</a>　/　<strong>English</strong></p>

<p align="center"><img src="assets/cover.jpg" width="100%" alt="Miniature City Atlas · Three travel covers for Tang County, Baoding and Beijing, rising from paper maps"></p>

<p align="center"><strong>Give your AI assistant a place name. Let a town rise from the paper.</strong></p>
<p align="center"><a href="SKILL.md">Open the skill</a>　 · 　<a href="https://github.com/xiaokangxxs/xiaokangxxs-miniature-city-atlas/archive/refs/heads/main.zip">Download ZIP</a>　 · 　<a href="references/field-notes.md">Northern field notes</a>　 · 　<a href="references/field-notes-south.md">Southern field notes</a>　 · 　<a href="references/lettering.md">Lettering</a></p>

## Try your hometown

Open an image-capable AI assistant. Give it the instructions in [SKILL.md](SKILL.md) once, then send a place name. Your next message can be as short as:

```text
Tang County
```

The skill is written in Chinese and takes the name of a city, street, island or scenic area. The assistant picks landmarks, plans three scenes of everyday life, then makes, typesets and checks a single finished cover. Web access helps verify names, bearings and coordinates. The repository contains no image model and asks for no API key.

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

## 01 / Northern edition

I started in Tang County, my hometown in Hebei. The tricky part was a single road. Follow the thin line of ink across the paper to the breakfast stall by the lake. At the foot of the hill, it turns into stone steps.

<p align="center">
  <a href="examples/tang-county.png"><img width="32%" src="assets/gallery/tang-county.jpg" alt="Tang County · Steps on Qingdu Mountain lead down to Tangyao Ancient Town by Yaomu Lake"></a>
  <a href="examples/baoding.png"><img width="32%" src="assets/gallery/baoding.jpg" alt="Baoding · The courtyards of the Zhili Governor’s Office and the curved banks of the Ancient Lotus Pond"></a>
  <a href="examples/beijing.png"><img width="32%" src="assets/gallery/beijing.jpg" alt="Beijing · From the Drum Tower towards Jingshan and the Forbidden City"></a>
</p>

<p align="center"><a href="examples/tang-county.png">01　Tang County</a>　 · 　<a href="examples/baoding.png">02　Baoding</a>　 · 　<a href="examples/beijing.png">03　Beijing</a><br><sub>Click a cover for the full image　/　1086 × 1448 px　/　3:4 portrait PNG</sub></p>

## 02 / Southern edition

Follow a pair of riverbanks in Shanghai, then look up from the kite lawn towards the towers of Shenzhen. In Guangzhou, there is time for tea by the Pearl River. End at West Lake in Hangzhou, where a causeway takes you out across the water.

<p align="center">
  <a href="examples/shanghai.png"><img width="24%" src="assets/gallery/shanghai.jpg" alt="Shanghai · The Huangpu River, the Bund and Lujiazui"></a>
  <a href="examples/shenzhen.png"><img width="24%" src="assets/gallery/shenzhen.jpg" alt="Shenzhen · Lianhua Hill and central Futian"></a>
  <a href="examples/guangzhou.png"><img width="24%" src="assets/gallery/guangzhou.jpg" alt="Guangzhou · The Pearl River, Canton Tower and Liede Bridge"></a>
  <a href="examples/hangzhou.png"><img width="24%" src="assets/gallery/hangzhou.jpg" alt="Hangzhou · West Lake, Su Causeway and Leifeng Pagoda"></a>
</p>

<p align="center"><a href="examples/shanghai.png">04　Shanghai</a>　 · 　<a href="examples/shenzhen.png">05　Shenzhen</a>　 · 　<a href="examples/guangzhou.png">06　Guangzhou</a>　 · 　<a href="examples/hangzhou.png">07　Hangzhou</a><br><sub>Open any plate for the original · <a href="references/field-notes-south.md">Map notes and coordinates</a></sub></p>

## A closer look

<p align="center"><img src="assets/details.jpg" width="100%" alt="Details from the three originals: market stalls in Tang County, lotus flowers in Baoding and a board game in Beijing"></p>

**Tang County · Market morning.** Steam rises from a breakfast pot. The vendor next door has a scale in the air. Zoom out to find six walkers climbing the hill.

**Baoding · Lotus season.** Five visitors trace the curve of the Ancient Lotus Pond. One leans over the rail, another stands with hands clasped behind his back.

**Beijing · A game in the shade.** Follow the axis south from the Drum Tower, past Jingshan to the Forbidden City. In a nearby alley, two bicycles pass before the players finish their game.

## Three checks before you share

| Where to look | What to check | Reference |
| :--- | :--- | :--- |
| Hide the title | Recognise the place from one main landmark and one or two supporting features. Check directions and shorelines. | [North](references/field-notes.md) · [South](references/field-notes-south.md) |
| Zoom in | Find three scenes and 15–20 miniature figures. Check that feet and wheels touch the ground, and hands meet objects. | [Figure counts by scene](examples/plates.json) |
| Read the type | Check the Chinese title, English name, coordinates and short local phrase. Fix typos on a separate layer. | [Type layers](examples/layers) · [Lettering helper](references/lettering.md) |

These are AI-generated artworks with compressed distances and terrain. Coordinates are local reference points, not directions. If you spot a mistake in a name, translation or bearing, please [link the image and a local source](https://github.com/xiaokangxxs/xiaokangxxs-miniature-city-atlas/issues/new).

## Star History

[![Recorded GitHub stars for Miniature City Atlas. Open Star History for the interactive chart.](assets/star-history.svg)](https://www.star-history.com/?repos=xiaokangxxs%2Fxiaokangxxs-miniature-city-atlas&type=date)

<sub>The chart shows recorded observations only, starting with a single point. Click it for Star History.　<a href="https://github.com/xiaokangxxs/xiaokangxxs-miniature-city-atlas/stargazers">Stargazers</a>　·　<a href="assets/stars.json">Data</a>　·　<a href="scripts/star_history.py">Manual update</a>: <code>python3 scripts/star_history.py</code></sub>

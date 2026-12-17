<p align="right"><a href="README.md">简体中文</a>　/　<b>English</b></p>

<p align="center"><img src="assets/atlas.svg" width="100%" alt="纸上微城 · Miniature City Atlas"></p>

<p align="center"><strong>Give it a place name. Watch a miniature town rise from a paper map.</strong></p>

<p align="center">
  <a href="examples/tang-county.png"><img width="32%" src="examples/tang-county.png" alt="Tang County, inspired by Qingdu Mountain, Yaomu Lake and Tangyao Ancient Town"></a>
  <a href="examples/baoding.png"><img width="32%" src="examples/baoding.png" alt="Baoding, inspired by the Zhili Governor’s Office, Ancient Lotus Pond and West Street"></a>
  <a href="examples/beijing.png"><img width="32%" src="examples/beijing.png" alt="Beijing, inspired by the Drum Tower, Jingshan and the Forbidden City"></a>
</p>

<p align="center"><a href="examples/tang-county.png">01　Tang County</a>　 · 　<a href="examples/baoding.png">02　Baoding</a>　 · 　<a href="examples/beijing.png">03　Beijing</a></p>

<p align="center"><sub>Open a cover for the full image　/　1086 × 1448 px　/　3:4 portrait　/　Not for navigation</sub></p>

## Make a cover

Copy the body of [SKILL.md](SKILL.md) into an assistant that can generate and inspect images. The instructions are in Chinese. Your next message can be as short as:

```text
Tang County
```

Alternatively, use the [Skills CLI](https://github.com/vercel-labs/skills) or [download the repository](https://github.com/xiaokangxxs/xiaokangxxs-miniature-city-atlas/archive/refs/heads/main.zip) for an assistant that supports folder-based skills.

```bash
npx skills add xiaokangxxs/xiaokangxxs-miniature-city-atlas
```

Once selected, the skill takes just a place name. It works at the scale of a town, a neighbourhood, a street, an island or a scenic area. To select it explicitly:

```text
$xiaokangxxs-miniature-city-atlas Beijing
```

The host provides image generation and visual inspection. Web access helps verify place names and landmarks against local sources. The repository itself contains no model and requires no API key.

## Three ways to read a map

**Tang County · Follow the shore.** Northeast of the county seat, Qingdu Mountain meets Yaomu Lake. The curve of the water leads into the streets of Tangyao Ancient Town.

**Baoding · Look across the street.** The straight sequence of courtyards at the Zhili Governor’s Office contrasts with the winding edges of the Ancient Lotus Pond. A baker hands over a warm flatbread. Look up the side street to find a lone cyclist.

**Beijing · Trace the axis.** Look south from the Drum Tower, past Jingshan, towards the Forbidden City. Under the tree beside the hill, two players are still at their board.

[Field notes and sources](references/field-notes.md)　·　[Transparent type layers](examples/layers)　·　[Plate data](examples/plates.json)

## Inspect the result

**Hide the title.** Are the slopes, shoreline, street pattern and two or three landmarks enough to identify the place? Follow a printed line until it becomes a raised street.

**Zoom in.** Find three small scenes tied to local life. Count the 15 to 20 planned figures by neighbourhood. Check feet, wheels and hands against the objects they touch.

**Step back.** The Chinese place name sits above a single line of English text and coordinates. A short, conversational Chinese phrase sits at bottom right. Correct a typo on its own layer without rebuilding the street.

[Full instructions](SKILL.md)　·　[Optional lettering helper](references/lettering.md)　·　[Automated checks](tests/test_letterpress.py)

---

<sub>Miniature City Atlas　/　<a href="https://github.com/xiaokangxxs">xiaokangxxs</a>　 · 　AI-generated artwork with compressed distances and terrain. Coordinates are approximate reference points.</sub>

<p align="right"><b>简体中文</b>　/　<a href="README.en.md">English</a></p>

<p align="center"><img src="assets/atlas.svg" width="100%" alt="纸上微城 · Miniature City Atlas"></p>

<p align="center"><strong>只给一个地名，做一张从纸质地图上长出来的微缩旅行封面。</strong></p>

<p align="center">
  <a href="examples/tang-county.png"><img width="32%" src="examples/tang-county.png" alt="唐县微缩封面，取景庆都山、尧母湖与唐尧古镇"></a>
  <a href="examples/baoding.png"><img width="32%" src="examples/baoding.png" alt="保定微缩封面，取景直隶总督署、古莲花池与西大街"></a>
  <a href="examples/beijing.png"><img width="32%" src="examples/beijing.png" alt="北京微缩封面，取景鼓楼、景山与故宫"></a>
</p>

<p align="center"><a href="examples/tang-county.png">01　唐县</a>　 · 　<a href="examples/baoding.png">02　保定</a>　 · 　<a href="examples/beijing.png">03　北京</a></p>

<p align="center"><sub>点击封面看原图　/　1086 × 1448 px　/　3:4 竖幅　/　非测绘图</sub></p>

## 先试一张

把 [SKILL.md](SKILL.md) 的正文复制到能生图、能看图的助手里，下一条消息只发地名：

```text
唐县
```

也可以用 [Skills CLI](https://github.com/vercel-labs/skills) 安装，或[下载整个仓库](https://github.com/xiaokangxxs/xiaokangxxs-miniature-city-atlas/archive/refs/heads/main.zip)交给支持目录技能的助手。

```bash
npx skills add xiaokangxxs/xiaokangxxs-miniature-city-atlas
```

选中「纸上微城」后，换成一座县城、一条街、一个岛或一处景区都可以。若同时装了多个技能，也可以显式指定：

```text
$xiaokangxxs-miniature-city-atlas 北京
```

地理核对需要可靠资料，联网时优先查当地政府、文旅机构和地标官网。图片由使用它的助手生成和检查，仓库不含生图模型，也不要求填写 API 密钥。

## 同一张纸，三种看法

**唐县，沿湖走。** 唐尧古镇的早点摊刚冒起热气，旁边的小摊已经支起了秤。沿着尧母湖看过去，六个背着包的人，正一前一后往庆都山上走。

**保定，隔街看。** 直隶总督署的院落一进接一进，古莲花池的岸线却是弯的。两者之间，有人从炉边接过热饼。往街巷里再看一眼，还能找到一辆自行车。

**北京，顺着中轴看。** 从鼓楼向南，经过景山，才到故宫。山脚下有人推车，旁边大树底下，一盘棋还没下完。

[取景笔记与坐标出处](references/field-notes.md)　·　[三张透明字层](examples/layers)　·　[排字数据](examples/plates.json)

## 判断一张图好不好

**遮住地名。** 能不能从坡、岸线、街道和两三个地标认出地方？纸上的一条线，能不能顺着走到立体的路面？

**放大街角。** 看三件正在发生的小事：谁在做、手里有什么、与周围的街巷有什么关系。按区域安排 15 至 20 个模型人偶，逐个看脚、车轮、手和物件有没有接上。

**回到整张。** 左上只印中文地名、英文名与坐标，右下留一句街头能听到的话。字排错了就改字层，不让整条街跟着重画。

[完整制作规则](SKILL.md)　·　[可选排字助手](references/lettering.md)　·　[自动检查](tests/test_letterpress.py)

---

<sub>纸上微城　/　<a href="https://github.com/xiaokangxxs">xiaokangxxs</a>　 · 　示例为 AI 创作，地形与距离经过艺术压缩，坐标仅作地点参考。</sub>

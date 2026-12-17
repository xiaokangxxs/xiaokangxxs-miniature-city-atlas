<p align="right"><strong>简体中文</strong>　/　<a href="README.en.md">English</a></p>

<p align="center"><img src="assets/cover.jpg" width="100%" alt="纸上微城 · Miniature City Atlas。唐县、保定、北京，三张从纸质地图上长出的旅行封面"></p>

<p align="center"><strong>给 AI 一个地名，让一座城从纸上长出来。</strong></p>
<p align="center"><a href="SKILL.md">打开技能</a>　 · 　<a href="https://github.com/xiaokangxxs/xiaokangxxs-miniature-city-atlas/archive/refs/heads/main.zip">下载 ZIP</a>　 · 　<a href="references/field-notes.md">北方取景</a>　 · 　<a href="references/field-notes-south.md">南方取景</a>　 · 　<a href="references/lettering.md">中文排字</a></p>

## 试试你的家乡

打开能生图、看图的 AI 助手，把 [SKILL.md](SKILL.md) 正文发给它。下一条消息只发一个地名：

```text
唐县
```

城市、县城、一条街、一座岛都可以试。助手会选取代表当地的景物，安排生活场景，生成、排字并检查一张完整封面。联网检索有助于核对地名、方位和坐标。仓库不含生图模型，不用在这里配置密钥。

<details>
<summary><strong>用命令行安装，或直接导入文件夹</strong></summary>

使用 [Skills CLI](https://github.com/vercel-labs/skills)：

```bash
npx skills add xiaokangxxs/xiaokangxxs-miniature-city-atlas
```

也可以[下载 ZIP](https://github.com/xiaokangxxs/xiaokangxxs-miniature-city-atlas/archive/refs/heads/main.zip)，解压后将含有 `SKILL.md` 的目录导入支持文件夹技能的助手。若助手支持显式调用，可以这样写：

```text
$xiaokangxxs-miniature-city-atlas 北京
```

只用技能不需要安装 Python。需要自己排字时，再看[透明字层制作方法](references/lettering.md)。

</details>

## 01 / 从唐县出发

第一张选了我的老家河北唐县。画面里最难安排的是一条路：从纸上印着的细线，走到湖边的早点摊，再顺着石阶上山。把这条路走通，整座小城就立起来了。

<p align="center">
  <a href="examples/tang-county.png"><img width="32%" src="assets/gallery/tang-county.jpg" alt="唐县 · 庆都山石阶沿着尧母湖落到唐尧古镇"></a>
  <a href="examples/baoding.png"><img width="32%" src="assets/gallery/baoding.jpg" alt="保定 · 直隶总督署的院落与古莲花池的弧形岸线"></a>
  <a href="examples/beijing.png"><img width="32%" src="assets/gallery/beijing.jpg" alt="北京 · 顺中轴从鼓楼望向景山、故宫"></a>
</p>

<p align="center"><a href="examples/tang-county.png">01　唐县</a>　 · 　<a href="examples/baoding.png">02　保定</a>　 · 　<a href="examples/beijing.png">03　北京</a><br><sub>点击看原图　/　1086 × 1448 px　/　3:4 竖幅 PNG</sub></p>

## 02 / 沿江，过山，到湖边

上海的外滩和陆家嘴隔江相望。深圳换一个视角，从莲花山的风筝草坪望向高楼。到广州，在珠江边喝会儿茶。最后走上杭州苏堤，让西湖的水面在脚下分开。

<p align="center">
  <a href="examples/shanghai.png"><img width="24%" src="assets/gallery/shanghai.jpg" alt="上海 · 黄浦江、外滩与陆家嘴"></a>
  <a href="examples/shenzhen.png"><img width="24%" src="assets/gallery/shenzhen.jpg" alt="深圳 · 莲花山与福田中心区"></a>
  <a href="examples/guangzhou.png"><img width="24%" src="assets/gallery/guangzhou.jpg" alt="广州 · 珠江、广州塔与猎德大桥"></a>
  <a href="examples/hangzhou.png"><img width="24%" src="assets/gallery/hangzhou.jpg" alt="杭州 · 西湖、苏堤与雷峰塔"></a>
</p>

<p align="center"><a href="examples/shanghai.png">04　上海</a>　 · 　<a href="examples/shenzhen.png">05　深圳</a>　 · 　<a href="examples/guangzhou.png">06　广州</a>　 · 　<a href="examples/hangzhou.png">07　杭州</a><br><sub>点开封面看原图　/　<a href="references/field-notes-south.md">南方四城取景与坐标</a></sub></p>

## 把街角放大

<p align="center"><img src="assets/details.jpg" width="100%" alt="三张原图局部：唐县早市，保定倚栏看荷，北京树下对弈"></p>

**唐县 · 早市**　锅里的热气刚冒上来，旁边的秤已经提起来了。再回到整张图里找找，山路上还有六个人。

**保定 · 看荷**　古莲花池边的五个人，有人探身，有人背着手。换成一条直栏杆，就看不出这段池岸怎么转弯了。

**北京 · 对弈**　从鼓楼到景山，再到故宫，视线一路向南。拐进胡同，一盘棋还没下完，两辆自行车已经过去了。

## 自己做图时，先看这三处

| 看哪里 | 怎么判断 | 参考 |
| :--- | :--- | :--- |
| 遮住地名 | 用一处主景、一两处配景交代地方特征。地标方向要对，内陆不添海。 | [北方](references/field-notes.md) · [南方](references/field-notes-south.md) |
| 放大街巷 | 三处生活场景，15–20 个模型人偶。脚踩实、轮着地，手和物件能对上。 | [三张图的人物分布](examples/plates.json) |
| 读一遍字 | 中文名、英文名与经纬度，再加一句本地日常话。错字改在独立图层上。 | [透明字层](examples/layers) · [排字工具](references/lettering.md) |

七张样图均为 AI 创作，地形和距离经过艺术压缩。坐标是每个地方的参考点，不用于导航。发现地名、方位或译法有误，欢迎带上[原图和当地资料反馈](https://github.com/xiaokangxxs/xiaokangxxs-miniature-city-atlas/issues/new)。

## Star History

[![纸上微城的 GitHub 星标记录，点击查看 Star History](assets/star-history.svg)](https://www.star-history.com/?repos=xiaokangxxs%2Fxiaokangxxs-miniature-city-atlas&type=date)

<sub>图中只绘制实际采样值，首日只有一个点。点击图表查看 Star History。　<a href="https://github.com/xiaokangxxs/xiaokangxxs-miniature-city-atlas/stargazers">当前星标</a>　·　<a href="assets/stars.json">记录</a>　·　<a href="scripts/star_history.py">手动刷新</a>：<code>python3 scripts/star_history.py</code></sub>

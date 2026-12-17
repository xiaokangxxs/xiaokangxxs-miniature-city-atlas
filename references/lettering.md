# 给无字底图排字 · Letterpress

[letterpress.py](../scripts/letterpress.py) 只生成**与底图同尺寸的透明 PNG 字层**。它不接触原图，不调用图像模型，不查地名，也不会联网获取字体。让宿主或图像编辑器以 100% 比例、左上角对齐叠放字层，导出一张成图，再重新打开核对。若宿主本身能准确排字，不必安装此工具。

The optional helper makes a transparent type layer, not a finished picture. Place it above an equally sized 3:4 image at 100% scale. It never reads the photograph. Supply your own locally licensed fonts and independently verified coordinates.

## 运行

在仓库根目录使用 Python 3。可在虚拟环境中安装两个依赖：

```bash
python3 -m pip install -r requirements.txt
```

示例为 macOS / Linux 命令。先把 3 个字体路径替换为本机对应文件，`--size` 换成**无字底图的实际像素**。若本机缺少手写体，可换成经许可的楷体。英文与坐标字体必须支持度数符号。

```bash
python3 scripts/letterpress.py \
  --size 1086x1448 --title '唐县' --name 'Tang County' \
  --lat 38.748477 --lon 114.982968 --note '上庆都山走走吧' \
  --title-font 'fonts/NotoSerifCJKsc-Regular.otf' \
  --latin-font 'fonts/Lora-Regular.ttf' \
  --note-font 'fonts/MaShanZheng-Regular.ttf' \
  --ink '#1f3536' --out tang-type.png
```

- 字体：TTF / OTF 用文件路径；TTC / OTC 可以用 `'文件路径#序号'` 选择子字体，从 0 起计。仓库不附带字体。
- 经纬度：填十进制度数，南纬、西经填负数。坐标自动取两位小数。正好在赤道或本初子午线时，0° 不标半球。非零但会舍入成零时停止，改为人工排字并提高精度。
- 输出：仅限 3:4，宽 300 到 6000 像素。程序会检查缺字、行宽、数字范围及文件名，拒绝覆盖已有文件。遇到长地名或信息不全，改排版或查资料，不能截断名称或编坐标。
- 对齐：左边距约画宽的 6.5%，标题上缘距纸边约画高的 5.2%，短句下缘约 4.3%。留白不合时，调整字层的位置或局部修改底图，不挤压建筑。

## 测试

```bash
python3 -m unittest discover -s tests -v
```

无字体时只运行文本、坐标及尺寸测试。指定含中文、拉丁字母和度数符号的字体可同时测试字层分区、缺字与超长标题：

```bash
ATLAS_TEST_FONT='fonts/NotoSerifCJKsc-Regular.otf' python3 -m unittest discover -s tests -v
```

验证脚本不会检查地理真伪、人物数量或文字是否压住建筑。这些都要在最终图片上逐项看。

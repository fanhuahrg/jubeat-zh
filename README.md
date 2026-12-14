# jubeat 简体中文贴图

V5 覆盖 3,632 张 PNG 中的 1,136 张，保留 2,496 张原图和 130 份格式元数据。术语、版式和验收标准见 [汉化规范](汉化规范.md)。

## 按用途选文件

| 目的 | 本地文件 | 用法 |
| --- | --- | --- |
| 查看原图与译图 | `jubeat-review-v5.html` | 浏览器离线打开，按路径或译文定位 |
| 核对表格 | `jubeat-inventory-v5.csv` | 用原表行号定位 `jubeta翻译.xlsx` 的 G 列，竖线表示换行 |
| 使用完整资源 | `d3-简体中文.zip` | 包含原目录和全部资源，另存原包 |
| 从原版应用全部替换 | `jubeat-zh-v5.zip` | 按相对路径合并 1,136 张 PNG |
| 从 V4 升级 | `jubeat-delta-v5.zip` | 仅覆盖 V4 已有工程，新增 632 张 PNG |

三个资源包按现有版本选一个。文件校验通过后仍需进游戏检查投币数字、按键切换、闭店时间、半透明叠加和长文本。

## 维护与校验

Git 保存排版脚本、译文、旧表索引和复核页模板。单独克隆仓库无法重建资源。请另行保留原包、历史版本、对照页、工作表和贴图目录。早期 batch03/data.json 含内嵌原图，也留在本地。

在 Windows 工程根目录运行，使用 Python 3.10 或更高版本、Pillow、NumPy、openpyxl 和 NotoSansSC-VF.ttf。仅核验现有成品时运行以下命令。

```powershell
python -X utf8 unified/verify5.py
```

V5 预期输出为 `OK 3762 3632 1136 632`，分别对应清单、PNG、累计替换和增量数量。核验同时读取原表备份 `unified/backup/jubeta翻译.xlsx`、当前工作表、原包、V4 累计包、V5 三个包、清单、`jubeat-v5.html` 和 `unified/zh/`。

修改时先备份本地成品。维护 `unified/final5.py` 的文字和排版，同步更新工作表 G 列。保留 `unified/sheet.json` 的旧表顺序。构建依赖旧版贴图及 `jubeat-live-85.html` 等历史文件。以下命令会更新本地产物，每步成功后再继续。

```powershell
python -X utf8 unified/final5.py
python -X utf8 unified/package5.py
python -X utf8 unified/verify5.py
python -X utf8 unified/review/build.py
```

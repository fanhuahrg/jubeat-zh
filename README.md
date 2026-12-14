# jubeat 简体中文贴图

## V7 批改版

本轮处理 12 条 V6 反馈，并同步 2 张同源地区贴图。修正光晕、背景、读卡箭头和手机图标，把“设置”改为深色。3 张启动警告页只改版本号。共 17 张变化，另外 1,119 张与 V6 逐字节相同。

- [批阅 V7](jubeat-review-v7.html) 默认显示 17 张修订图。左侧切换 V6 和原图，右侧查看 V7。批注单独保存，可导出 V7 反馈 JSON。
- [V7 游戏安装包](jubeat-V7-data_mods.zip) 内含全部 1,136 张汉化贴图及安装、回退说明。退出游戏并备份，移出旧汉化模组和缓存，再将 data_mods 合并到 contents。
- [完整替换包](jubeat-zh-v7.zip) 和 [V6 至 V7 增量包](jubeat-delta-v7.zip) 使用翻译工程路径。[全资源包](d3-简体中文-v7.zip) 还包含保留的原图及元数据。
- [翻译表](jubeta翻译-v7.xlsx)、[资源清单](jubeat-inventory-v7.csv) 和 [修订记录](jubeat-feedback-v7.csv) 按行号对应。启动页及相关成品含译者指定的反馈联系方式。

以上链接均指向本地成品。Git 跟踪脚本、批阅模板和构建所需的修订清单。保留本地原始反馈、联系方式、原包和各版本成品。V6、V7 分别从各自目录的 revisions.json 读取修订内容，并核对上一版的原图、译图和译文。每次构建须保留上一版本的汉化包、清单和工作表。

在 Windows 工程目录中安装下文所列 Python 依赖、Playwright 和 Chrome。准备好 V6 后，按顺序构建 V7。最后一步用独立浏览器环境验证对照、筛选和反馈导出。打包不会安装到游戏。

```powershell
foreach ($step in 'build','package','mod','review','test') {
    python -X utf8 "unified/v7/$step.py"
    if ($LASTEXITCODE) { throw "V7 构建失败 $step" }
}
```

## V6 批改版

已处理 V5 的 88 条修改意见，同步另外两张同源地区贴图。仍有 1,136 张汉化 PNG，90 张变化，1,046 张与 V5 相同。V5 及其工作表保留。

- [批阅 V6](jubeat-review-v6.html) 默认显示这次修订，左侧可切换 V5 和原图。记录与 V5 独立。
- [游戏安装包](jubeat-V6-data_mods.zip) 含安装、回退说明。应用前退出游戏，将 V5 模组和缓存移到加载目录外。
- [完整替换包](jubeat-zh-v6.zip) 和 [V5 至 V6 增量包](jubeat-delta-v6.zip) 沿用翻译工程相对路径。[全资源包](d3-简体中文-v6.zip) 含未变更的原图和元数据。
- [翻译表](jubeta翻译-v6.xlsx)、[资源清单](jubeat-inventory-v6.csv)、[逐条修订记录](jubeat-feedback-v6.csv) 可按原表行号和路径关联。
- 三张启动警告页保留原警告和版权署名，并含译者指定的公开联系方式。发布前请核对。

构建使用原 V5 成品、Chrome 和 Playwright。请在本地保留 unified/v6/contact.local.json（四行署名、说明、联系方式及账号组成的 JSON 数组），依次运行 unified/v6 下的 build.py、package.py、review.py、mod.py、test.py。游戏安装目录独立于工程，打包不会改变游戏。

## V5 归档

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

from check import *
mod=root/'jubeat-V7-data_mods.zip'
prefix='data_mods/zh_CN_V7/d3/model/'
with zipfile.ZipFile(root/'jubeat-zh-v7.zip') as z:
 mapping={prefix+k.split('/',1)[1]:k for k in z.namelist()}
 assert len(mapping)==len(z.namelist())==1136
 with zipfile.ZipFile(mod,'w',zipfile.ZIP_DEFLATED) as out:
  for path,k in mapping.items():out.writestr(path,z.read(k))
  out.writestr('安装说明.txt',('''jubeat 简体中文贴图  V7
繁水屋Club  ·  翻译  fanfan、Harris
适用于已使用 data_mods 加载贴图的版本。此压缩包内含启动页署名与反馈 QQ。

1. 完全退出游戏。备份原来的模组，把旧版汉化模组（如 zh_CN_V5、zh_CN_V6）和当前 _cache 移到 data_mods 之外，以免旧贴图覆盖新版。其他模组请保留。
2. 合并本包内的 data_mods 到游戏 contents。核对路径为 contents\\data_mods\\zh_CN_V7\\d3\\model。
3. 用原来加载汉化的方式启动游戏，等待自动重建缓存。旧快捷方式即使标注 V5，也可以继续启动游戏。
4. 检查 log.txt 是否包含 data_mods/zh_CN_V7。新版警告页附有繁水屋Club 的汉化说明和两位译者的联系方式。
5. 还原时退出游戏，将 zh_CN_V7 及新缓存移出 data_mods，再放回先前备份的模组和缓存。无需改动存档、游戏原始文件及 d3.zip。
''').replace('\n','\r\n').encode('utf-8-sig'))
 with zipfile.ZipFile(mod) as out:
  assert out.testzip() is None
  for path,k in mapping.items():assert out.read(path)==z.read(k)
 game=Path('D:/GAME/jubeat/L44-2025020500/contents/data_mods/zh_CN_V5/d3/model')
 if game.exists():
  relative={p.relative_to(game).as_posix() for p in game.rglob('*.png')}
  assert {k[len(prefix):] for k in mapping}==relative
  print('Matched installed V5 paths:',len(relative))
print('V7 data_mods:',len(mapping),mod.stat().st_size)

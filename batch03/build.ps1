Add-Type -AssemblyName System.Drawing
Add-Type -AssemblyName System.IO.Compression.FileSystem
$z=[IO.Compression.ZipFile]::OpenRead((Resolve-Path d3.zip))
$entries=@($z.Entries|Where-Object FullName -Match '(information|jukebox|result_panel|result)_text_ja/.*png')
$ErrorActionPreference='Stop'
$map=[ordered]@{
'1'='今日推荐曲目';'3'='游玩即可|获得 jwatt';'4'='游玩即可|获得 jwatt';'11'='随机全连挑战曲目';'12'='尚未设置。|可在 e-amusement 网站上设置。'
'18'='正在播放的曲目';'21'='选择喜欢的曲目';'22'='跟着音乐的节奏|轻触面板即可！';'23'='标记完全闭合的瞬间|就是最佳时机';'25'='和朋友一起';'26'='和全国的玩家一起';'28'='将交通卡、购物卡等 IC 卡|或支持电子支付的手机靠近读卡器…';'29'='就能保存游玩数据！'
'34'='收到称号部件！';'35'='收到新曲目！';'37'='只有达到|RATING C|或以上才会|记录 jubility。'
'40'='全连挑战';'41'='全连挑战成功';'44'='今日推荐曲目';'45'='首次游玩';'46'='匹配';'48'='收集 S 评价';'49'='「猜你喜欢？」曲目'
'50'='游玩全连|挑战曲目';'51'='全连挑战|成功';'52'='首次游玩|该谱面';'53'='4 人匹配';'54'='游玩|ACHIEVEMENT|指定曲目';'55'='匹配的玩家|达成|FULL COMBO';'56'='匹配的玩家|达成|EXCELLENT';'57'='游玩全部谱面|奖励';'58'='游玩曲目';'59'='2 人匹配';'60'='3 人匹配';'61'='本地匹配'
}
$font=[Drawing.FontFamily]::new('Microsoft YaHei UI')
$meta=foreach($key in $map.Keys){
$i=[int]$key;$e=$entries[$i];$k=$e.FullName
$s=$e.Open();$ms=[IO.MemoryStream]::new();$s.CopyTo($ms);$s.Dispose();$ms.Position=0
$im=[Drawing.Bitmap]::new($ms);$w=$im.Width;$h=$im.Height
$l=$w;$t=$h;$r=$u=0
for($x=0;$x -lt $w;$x++){for($y=0;$y -lt $h;$y++){if($im.GetPixel($x,$y).A -gt 178){
$l=[math]::Min($l,$x);$r=[math]::Max($r,$x);$t=[math]::Min($t,$y);$u=[math]::Max($u,$y)
}}}
$b=[Drawing.Bitmap]::new($w,$h);$g=[Drawing.Graphics]::FromImage($b);$g.SmoothingMode='AntiAlias'
$lines=$map[$key].Split('|');$n=$lines.Count
$size=switch($i){ {$_ -in 1,11} {17} {$_ -in 3,4} {11} 12 {13} 18 {13} 21 {25} 22 {22} 23 {24} 25 {22} 26 {21} 28 {19} 29 {27} {$_ -in 34,35} {14} 37 {13} default {if($i -ge 50){14}else{11.5}} }
$left=$i -in 3,4,12,37 -or ($i -ge 40 -and $i -lt 50)
$cx=if($i -ge 50){80}else{($l+$r+1)/2}
$cy=($t+$u+1)/2
$step=[math]::Min($size*1.29,($h-4)/$n)
$cy=[math]::Clamp([double]$cy,[double]($step*$n/2),[double]($h-$step*$n/2))
$j=0
foreach($line in $lines){
$p=[Drawing.Drawing2D.GraphicsPath]::new()
$p.AddString($line,$font,0,100,[Drawing.PointF]::Empty,[Drawing.StringFormat]::GenericTypographic)
$a=$p.GetBounds();$max=if($left){$w-$l-3}else{2*[math]::Min($cx,$w-$cx)-6}
$sc=[math]::Min($size/100,$max/$a.Width)
$xx=if($left){$l}else{$cx-$a.Width*$sc/2}
$yy=$cy+($j-($n-1)/2)*$step-$a.Height*$sc/2
$m=[Drawing.Drawing2D.Matrix]::new([single]$sc,0,0,[single]$sc,[single]($xx-$a.X*$sc),[single]($yy-$a.Y*$sc));$p.Transform($m)
foreach($q in 6,4,2,1){
$pen=[Drawing.Pen]::new([Drawing.Color]::FromArgb((100/$q),0,240,247),[single]($q*$size/12));$pen.LineJoin='Round';$g.DrawPath($pen,$p);$pen.Dispose()
}
$g.FillPath([Drawing.Brushes]::White,$p);$j++
}
$out="$pwd/batch03/zh/$k";[IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($out))|Out-Null
$b.Save($out,[Drawing.Imaging.ImageFormat]::Png)
@{k=$k;zh=$map[$key];orig=[Convert]::ToBase64String($ms.ToArray());id=$i}
$g.Dispose();$b.Dispose();$im.Dispose();$ms.Dispose()
}
$meta|ConvertTo-Json|Set-Content batch03/data.json


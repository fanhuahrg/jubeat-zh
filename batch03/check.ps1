Add-Type -AssemblyName System.Drawing
$b=[Drawing.Bitmap]::new(960,1100);$g=[Drawing.Graphics]::FromImage($b);$g.Clear([Drawing.Color]::FromArgb(27,35,51));$i=0
foreach($a in (Get-Content batch03/data.json -Raw|ConvertFrom-Json)){
$im=[Drawing.Image]::FromFile("$pwd/batch03/zh/"+$a.k)
$r=[math]::Min(305/$im.Width,86/$im.Height)
$g.DrawImage($im,[int](320*($i%3)),[int](90*[math]::Floor($i/3)),[int]($im.Width*$r),[int]($im.Height*$r));$i++
}
$b.Save("$pwd/batch03/preview.png")

Add-Type -AssemblyName System.Drawing
Add-Type -AssemblyName System.IO.Compression.FileSystem
$z=[IO.Compression.ZipFile]::OpenRead((Resolve-Path d3.zip))
$entries=@($z.Entries|Where-Object FullName -Match '(information|jukebox|result_panel|result)_text_ja/.*png')
$b=[Drawing.Bitmap]::new(1200,([math]::Ceiling($entries.Count/2)*52))
$g=[Drawing.Graphics]::FromImage($b);$g.Clear([Drawing.Color]::Gray)
$i=0
foreach($e in $entries){
$s=$e.Open();$im=[Drawing.Image]::FromStream($s)
$x=600*($i%2);$y=52*[math]::Floor($i/2)
$g.DrawString("$i $($im.Width)x$($im.Height)",[Drawing.Font]::new('Arial',10),[Drawing.Brushes]::Yellow,$x,$y)
$r=[math]::Min(510/$im.Width,50/$im.Height)
$g.DrawImage($im,[int]($x+86),[int]$y,[int]($im.Width*$r),[int]($im.Height*$r))
$s.Dispose();$i++
}
$b.Save("$pwd\batch03\ja.png")

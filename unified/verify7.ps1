#requires -Version 7.0
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot
function Read-PngHashes([string]$file, [string]$prefix = '') {
    $zip = [IO.Compression.ZipFile]::OpenRead((Join-Path $root $file))
    $map = @{}
    try {
        foreach ($entry in $zip.Entries) {
            $path = $entry.FullName
            if (!$path.EndsWith('.png') -or !$path.StartsWith($prefix)) { continue }
            $stream = $entry.Open()
            try { $map.Add($path.Substring($prefix.Length), (Get-FileHash -InputStream $stream).Hash) }
            finally { $stream.Dispose() }
        }
    } finally { $zip.Dispose() }
    return $map
}
$v6 = Read-PngHashes 'jubeat-zh-v6.zip'
$v7 = Read-PngHashes 'jubeat-zh-v7.zip'
$delta = Read-PngHashes 'jubeat-delta-v7.zip'
$full = Read-PngHashes 'd3-简体中文-v7.zip'
$mod = Read-PngHashes 'jubeat-V7-data_mods.zip' 'data_mods/zh_CN_V7/d3/model/'
if ($v6.Count -ne 1136 -or $v7.Count -ne 1136 -or $mod.Count -ne 1136 -or $full.Count -ne 3632 -or $delta.Count -ne 17) {
    throw "PNG 数量异常 V6=$($v6.Count) V7=$($v7.Count) mod=$($mod.Count) full=$($full.Count) delta=$($delta.Count)"
}
$changed = 0
foreach ($path in $v7.Keys) {
    $hash = $v7[$path]
    $key = $path.Substring($path.IndexOf('/') + 1)
    if (!$v6.ContainsKey($path) -or $hash -ne $full[$path] -or $hash -ne $mod[$key]) { throw "包间差异 $path" }
    if ($hash -ne $v6[$path]) {
        $changed++
        if ($delta[$path] -ne $hash) { throw "增量不匹配 $path" }
    }
}
if ($changed -ne $delta.Count) { throw "变化数量异常 $changed" }
"OK V7 = 1136, V6 -> V7 = $changed, full = 3632, data_mods = 1136"

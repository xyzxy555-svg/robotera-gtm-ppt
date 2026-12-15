param([Parameter(Mandatory=$true)][string]$Path)
$ErrorActionPreference="Stop"
$file=(Resolve-Path -LiteralPath $Path).Path
$dir=Join-Path (Split-Path $file) ("review-"+[guid]::NewGuid().ToString('N').Substring(0,8))
New-Item -ItemType Directory -Path $dir | Out-Null
$app=New-Object -ComObject PowerPoint.Application
$deck=$app.Presentations.Open($file,-1,0,0)
try {
    $issues=@()
    for($i=1;$i -le $deck.Slides.Count;$i++){
        $slide=$deck.Slides.Item($i)
        $slide.Export((Join-Path $dir ("{0:D2}.png" -f $i)),"PNG",1600,900)
        foreach($s in $slide.Shapes){
            if($s.HasTextFrame -and $s.TextFrame.HasText){
                $t=$s.TextFrame.TextRange
                if($t.BoundHeight -gt $s.Height+3 -or $t.BoundWidth -gt $s.Width+3){
                    $issues+="Slide $i / $($s.Name) / check text bounds"
                }
            }
        }
    }
    Write-Output $dir
    if($issues.Count){$issues; exit 1}
} finally {$deck.Close()}

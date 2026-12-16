param([Parameter(Mandatory=$true)][string]$Path)
$ErrorActionPreference="Stop"
$file=(Resolve-Path -LiteralPath $Path).Path
$batch=Test-Path -LiteralPath $file -PathType Container
if($batch){
    $files=@(Get-ChildItem -LiteralPath $file -Filter '*.pptx' -File | Where-Object {$_.Name -match '^[0-9]+\.pptx$'} | Sort-Object BaseName)
    if(!$files.Count){throw "No numbered PowerPoint proofs in $file"}
    $parent=$file
} else {
    $files=@(Get-Item -LiteralPath $file)
    $parent=Split-Path $file
}
$dir=Join-Path $parent ("review-"+[guid]::NewGuid().ToString('N').Substring(0,8))
New-Item -ItemType Directory -Path $dir | Out-Null
$app=New-Object -ComObject PowerPoint.Application
$issues=@()
foreach($item in $files){
$deck=$app.Presentations.Open($item.FullName,-1,0,0)
try {
    for($i=1;$i -le $deck.Slides.Count;$i++){
        $slide=$deck.Slides.Item($i)
        $name=if($batch){"$($item.BaseName)-$i.png"}else{"{0:D2}.png" -f $i}
        $slide.Export((Join-Path $dir $name),"PNG",1600,900)
        foreach($s in $slide.Shapes){
            if($s.HasTextFrame -and $s.TextFrame.HasText){
                $t=$s.TextFrame.TextRange
                if($t.BoundHeight -gt $s.Height+3 -or $t.BoundWidth -gt $s.Width+3){
                    $issues+="$name / $($s.Name) / check text bounds"
                }
            }
        }
    }
} finally {$deck.Close()}
}
Write-Output $dir
if($issues.Count){$issues; exit 1}

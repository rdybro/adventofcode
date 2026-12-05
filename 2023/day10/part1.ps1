
# Advent of Code 2023
# Rasmus Dybro Larsen
# Day 10 - Part 1

#$inputContent = Get-Content -LiteralPath input.txt
$inputContent = Get-Content -LiteralPath input_example1.txt
#$inputContent = Get-Content -LiteralPath input_example2.txt

$map = @()
$s = $null

for($i = 0; $i -lt $inputContent.Count; $i++) {

    $characterArray = $inputContent[$i].ToCharArray()
    $map += , @($characterArray)

    if($characterArray -contains "S") {

        for($j = 0; $j -lt $characterArray.Count; $j++) {

            if($characterArray[$j] -eq "S") { $s = @($i,$j) }
        }
    }
}

# Init queue
$queue = New-Object System.Collections.Generic.List[System.Array]

if($map[$s[0]-1][$s[1]] -ne ".") { $queue.Add(@($s[0]-1,$s[1])) }
if($map[$s[0]+1][$s[1]] -ne ".") { $queue.Add("2") }
if($map[$s[0]][$s[1]-1] -ne ".") { $queue.Add("3") }
if($map[$s[0]][$s[1]+1] -ne ".") { $queue.Add("4") }

Write-Host "--- $s ---"

# The answer is 
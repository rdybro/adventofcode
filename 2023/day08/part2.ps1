
# Advent of Code 2023
# Rasmus Dybro Larsen
# Day 8 - Part 2

$inputContent = Get-Content -LiteralPath input.txt
#$inputContent = Get-Content -LiteralPath input_example3.txt

$instructions = $null
$nodes = @{}
$currentNodes = @{}

foreach($line in ($inputContent | Where-Object { $_ })) {

    if(-not $instructions) { $instructions = $line }
    else {

        $lineSplit = $line.Split("=").Trim()
        $nextLocations = $lineSplit[1].Replace("(","").Replace(")","").Split(",").Trim()

        $nodes.Add($lineSplit[0],$nextLocations)

        if($lineSplit[0] -like "*A") { $currentNodes.Add($currentNodes.Count,$lineSplit[0]) }
    }
}

$instructionsConverted = $instructions.Replace("L","0").Replace("R","1").ToCharArray()
$nextLocation = "AAA"
$steps = 0

for($i = 0; $i -lt $instructionsConverted.Count; $i++) {

    $allCurrentNodesZ = $true

    for($j = 0; $j -lt $currentNodes.Count; $j++) {

        $nextLocation = $nodes[$currentNodes[$j]][[int]$instructionsConverted[$i].ToString()]
        
        if($nextLocation -notlike "*Z") { $allCurrentNodesZ = $false }

        $currentNodes[$j] = $nextLocation
    }

    $steps++

    write-host $currentNodes
    write-host "steps $steps"
    
    if($allCurrentNodesZ) { $i = $instructionsConverted.Count }
    elseif($i -eq ($instructionsConverted.Count - 1)) { $i = -1 }
}

Write-Host "$steps steps are required to get from AAA to ZZZ."

# The answer is 
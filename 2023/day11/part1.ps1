
# Advent of Code 2023
# Rasmus Dybro Larsen
# Day 11 - Part 1

$inputContent = Get-Content -LiteralPath input.txt
#$inputContent = Get-Content -LiteralPath input_example.txt

for($i = 0; $i -lt $inputContent[0].Length; $i++) {

    $columnOnlyEmptySpace = $true

    foreach($line in $inputContent) {

        if($line[$i] -eq "#") { $columnOnlyEmptySpace = $false }
    }

    if($columnOnlyEmptySpace) {

        for($j = 0; $j -lt $inputContent.Count; $j++) {

            $inputContent[$j] = $inputContent[$j].Substring(0,$i) + "." + $inputContent[$j].Substring($i)
        }

        $i++
    }
}

$map = @()
$galaxies = @()
$k = -1

foreach($line in $inputContent) {
    
    $k++
    $characterArray = $line.ToCharArray()
    $map += , @($characterArray)

    if($characterArray -contains "#") {
        
        for($l = 0; $l -lt $characterArray.Count; $l++) {
            
            if($characterArray[$l] -eq "#") { $galaxies += , @($k,$l) }
        }
    }
    else {
        $map += , @($characterArray)
        $k++
    }
}

$distances = @{}

foreach($galaxySource in $galaxies) {

    $galaxySourceCoordinates = "$($galaxySource[0])-$($galaxySource[1])"

    foreach($galaxyDestination in $galaxies) {

        $galaxyDestinationCoordinates = "$($galaxyDestination[0])-$($galaxyDestination[1])"

        if(($galaxySourceCoordinates -ne $galaxyDestinationCoordinates) -and ($distances.Keys -notcontains "$galaxySourceCoordinates;$galaxyDestinationCoordinates") -and ($distances.Keys -notcontains "$galaxyDestinationCoordinates;$galaxySourceCoordinates")) {

            $distance = [math]::Abs($galaxySource[0]-$galaxyDestination[0]) + [math]::Abs($galaxySource[1]-$galaxyDestination[1])

            $distances.Add("$galaxySourceCoordinates;$galaxyDestinationCoordinates",$distance)
        }
    }
}

$distanceSum = ($distances.Values | Measure-Object -Sum).Sum

Write-Host "The sum of the shortest path between all galaxy pairs is $distanceSum."

# The answer is 
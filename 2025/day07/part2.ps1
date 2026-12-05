
# Advent of Code 2025
# Rasmus Dybro Larsen
# Day 7 - Part 2

#$inputContent = Get-Content -LiteralPath input.txt
$inputContent = Get-Content -LiteralPath input_example.txt

$startingLocation = [string[]]$inputContent[0].ToCharArray().IndexOf("S")
$beams = [System.Collections.ArrayList]::new()
$beams.Add("0,$startingLocation")

for($i = 0; $i -lt $inputContent.Count; $i++) {

    $beams | Where-Object { $_ -match "$i,[0-9]" }
}

while($line = $inputReader.ReadLine()) {

    $charArray = [string[]]$line.ToCharArray()

    if(-not $startingLocation) {
        
        $startingLocation = $charArray.IndexOf("S")
        $beams += $startingLocation
    }
    else {

        $newArray = @()

        foreach($beam in $beams) {

            if($charArray[$beam] -eq "^") {
                
                $newArray += $beam-1
                $newarray += $beam+1
                $totalSplits++
            }
            else { $newArray += $beam }
        }

        $beams = $newArray# | Sort-Object -Unique
    }
}

Write-Host "The beam splits $totalSplits times."

# The answer is 
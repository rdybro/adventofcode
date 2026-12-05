
# Advent of Code 2023
# Rasmus Dybro Larsen
# Day 3 - Part 1

#$inputContent = Get-Content -LiteralPath input.txt
$inputContent = Get-Content -LiteralPath input_example.txt

$locationsQueue = [System.Collections.Generic.List[string]]::new()
$locationsChecked = [System.Collections.Generic.List[string]]::new()

$numbers = @()

for($y = 0; $y -lt $inputContent.Count; $y++) {

    $line = $inputContent[$y].ToCharArray()

    for($x = 0; $x -lt $line.Count; $x++) {

        if($line[$x] -notin @("1","2","3","4","5","6","7","8","9","0",".")) {

            $locationsChecked.Add("$x;$y")
            $array = @("$($x-1);$($y-1)","$x;$($y-1)","$($x+1);$($y-1)","$($x-1);$y","$($x+1);$y","$($x-1);$($y+1)","$x;$($y+1)","$($x+1);$($y+1)")

            foreach($string in $array) { $locationsQueue.Add($locationString) }
        }
    }
}

while($locationsQueue) {

    if($locationsQueue[0] -notin $locationsChecked) {

        $locationSplit = $locationsQueue[0].Split(";")

        $line = $inputContent[$locationSplit[1]].ToCharArray()

        if($line[$locationSplit[0]] -in @("1","2","3","4","5","6","7","8","9","0")) {

            $numberString = ""
            $x = $locationSplit[0]
            $continueCheck = $true

            while($continueCheck) {

                $x--
                if($line[$x] -eq ".") { $continueCheck = $false }
                else { $numberString = $line[$x] + $numberString }
            }

            $x = $locationSplit[0]
            $continueCheck = $true

            while($continueCheck) {

                $x++
                if($line[$x] -eq ".") { $continueCheck = $false }
                else { $numberString = $line[$x] + $numberString }
            }

            $numbers += $numberString
        }

        $locationsChecked.Add($locationsQueue[0])
    }

    $locationsQueue.RemoveAt(0)
}


#Write-Host "The sum of game IDs of all possible games is $sum."

# The answer is 2.076
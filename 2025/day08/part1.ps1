
# Advent of Code 2025
# Rasmus Dybro Larsen
# Day 8 - Part 1

$inputFile = "example"

switch($inputFile) {
    "example" {
        $inputContentFile = "input_example.txt"
        $connectionsToUse = 10
    }
    Default {
        $inputContentFile = "input.txt"
        $connectionsToUse = 1000
    }
}

$inputContent = Get-Content -LiteralPath $inputContentFile
$connections = New-Object System.Collections.Generic.List[PSCustomObject]

$connectionsAdded = 0
$distanceThreshold = 0

write-host (Get-Date)

foreach($junctionBox1 in $inputContent) {

    [int[]]$junctionBox1Split = $junctionBox1.Split(",")

    foreach($junctionBox2 in $inputContent | Where-Object { $_ -ne $junctionBox1 }) {

        $checkString = (@($junctionBox1,$junctionBox2) | Sort-Object) -join "-"

        if($connections.CheckString -notcontains $checkString) {
            
            [int[]]$junctionBox2Split = $junctionBox2.Split(",")
        
            # Calculate differences
            $distanceX = $junctionBox2Split[0] - $junctionBox1Split[0]
            $distanceY = $junctionBox2Split[1] - $junctionBox1Split[1]
            $distanceZ = $junctionBox2Split[2] - $junctionBox1Split[2]
        
            # Apply the distance formula: sqrt(distanceX^2 + distanceY^2 + distanceZ^2)
            # $distance = [math]::Sqrt([math]::Pow($distanceX,2) + [math]::Pow($distanceY,2) + [math]::Pow($distanceZ,2))
            # I'm omitting the square root, as it isn't necessary, it saves a computation, and allows us to calculate with ints
        
            [int]$distance = [math]::Pow($distanceX,2) + [math]::Pow($distanceY,2) + [math]::Pow($distanceZ,2)
        
            $object = [PSCustomObject]@{
                From = $junctionBox1
                To = $junctionBox2
                Distance = $distance
                CheckString = $checkString
            }
            
            $connections.Add($object)
        }
    }
}

$connections.Count

$circuits = New-Object System.Collections.Generic.List[string]

foreach($connection in $connections | Sort-Object Distance -Top $connectionsToUse) {

    $circuitCheckFrom = $circuits | Where-Object { $_ -like "*$($connection.From)*" }
    $circuitCheckTo = $circuits | Where-Object { $_ -like "*$($connection.To)*" }

    if($circuitCheckFrom -and $circuitCheckTo) {

        write "ups $($connection.CheckString) // $circuitCheckFrom // $circuitCheckTo"

        if($circuitCheckFrom -ne $circuitCheckTo) {
            
            write "hov"
            #$circuits[$circuits.IndexOf($circuitCheckFrom)] += "-$circuitCheckTo"
            #$circuits.Remove($circuitCheckTo) | Out-Null
        }

        #$circuits.Add($connection.CheckString)
    }
    elseif($circuitCheckFrom) {

        $circuits[$circuits.IndexOf($circuitCheckFrom)] += "-$($connection.To)"
    }
    elseif($circuitCheckTo) {

        $circuits[$circuits.IndexOf($circuitCheckTo)] += "-$($connection.From)"
    }
    else {

        # If none of the ends in the connection is a part of a circuit, create a new
        $circuits.Add($connection.CheckString)
    }
}

Write-Host "$($circuits.Count)"

# The answer is 

write-host (Get-Date)

Write $circuits
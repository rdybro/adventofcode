
# Advent of Code 2025
# Rasmus Dybro Larsen
# Day 10 - Part 1

#$inputReader = New-Object System.IO.StreamReader("$((Get-Location).Path)\input.txt")
$inputReader = New-Object System.IO.StreamReader("$((Get-Location).Path)\input_example.txt")

$result = 0

while($line = $inputReader.ReadLine()) {

    $lineSplit=$line.Split(" ")
    $target=$lineSplit[0].Replace("[","").Replace("]","")

    $targetString = "("

    for($i = 0; $i -lt $target.Length; $i++) {

        if($target.Substring($i,1) -eq "#") {

            if($targetString -eq "(") { $targetString += "$i" }
            else { $targetString =+ ",$i" }
        }
    }

    $targetString += ")"

    if($line -like "*$targetString*") { $result = 1 }
    else{

        $low=3
        $queue=New-Object System.Collections.Generic.List[string]
    
        foreach($button in $lineSplit | Where-Object { $_ -like "(*)" }) {
            
            [string[]]$current=$target.Replace("#",".").ToCharArray()
            $buttonSplit=$button.Replace("(","").Replace(")","").Split(",")
        
            foreach($b in $buttonSplit) { $current[$b]="#" }
        
            $queue.Add("$(-join $current) $button")
        }
    
        write "$target"
    
        while($queue) {
            
            $this = $queue[0]
            write "q $this"
            $queue.RemoveAt(0)
            $thisSplit = $this.Split(" ")
        
            if(($thisSplit | Where-Object{$_ -like "(*)"}).Count -lt $low) {

                foreach($button in $lineSplit | Where-Object { ($_ -like "(*)") -and ($this -notlike "*$_*") }) {

                    $queue.Add("$this $button")
                }
            }
        }
    }
}

Write-Host "$result"

# The answer is 
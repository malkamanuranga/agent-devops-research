param(
  [string]$Task = "task-01",
  [int]$From = 1,
  [int]$To = 5,
  [string]$Model = "qwen2.5-coder:7b",
  [string[]]$Conditions = @("A", "B", "C")
)
& "$PSScriptRoot\check_env.ps1"
if ($LASTEXITCODE -ne 0) { exit 1 }
$tag = $Model.Replace(":", "-").Replace("/", "-")
foreach ($i in $From..$To) {
  foreach ($c in $Conditions) {
    $dir = "results\runs\${Task}_${c}_${tag}_${i}"
    if (Test-Path $dir) { Write-Host "skip $dir"; continue }
    python harness\run_agent.py $Task $c $Model $i
    if ($LASTEXITCODE -ne 0) { Write-Host "Run failed, stopping batch."; exit 1 }
    git add .
    git commit -m "Add run $i condition $c for $Task"
    git push
  }
}
python harness\rescan.py
git add .
git commit -m "Rescan runs after batch"
git push


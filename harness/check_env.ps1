docker ps > $null 2>&1
if ($LASTEXITCODE -ne 0) {
  Write-Host "FAIL: Docker is not running or is paused (whale icon -> Resume)"
  exit 1
}
try {
  $null = Invoke-RestMethod http://localhost:11434 -TimeoutSec 5
} catch {
  Write-Host "FAIL: Ollama is not running (open the Ollama app)"
  exit 1
}
Write-Host "OK: Docker and Ollama are ready"
exit 0

$ErrorActionPreference = 'Stop'
$tools = Join-Path $PSScriptRoot '../../.tools'
$jdk = Get-ChildItem $tools -Directory -Filter 'jdk-21*' -ErrorAction SilentlyContinue | Select-Object -First 1
if ($jdk) { $env:JAVA_HOME = $jdk.FullName; $env:PATH = "$env:JAVA_HOME\bin;$env:PATH" }
$maven = Join-Path $tools 'apache-maven-3.9.9/bin'
if (Test-Path $maven) { $env:PATH = "$(Resolve-Path $maven);$env:PATH" }
$docker = Join-Path $env:LOCALAPPDATA 'Programs/DockerDesktop/resources/bin'
if (Test-Path $docker) { $env:PATH = "$docker;$env:PATH" }

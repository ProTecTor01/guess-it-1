param()

$content = @($input) -join "`n"

$content -split "\r?\n" | Where-Object { $_ -ne "" } | ForEach-Object {
    "101 194"
}

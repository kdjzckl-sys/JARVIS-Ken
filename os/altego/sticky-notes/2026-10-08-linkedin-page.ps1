# PRISM sticky note -- yellow, always on top. Fired by scheduled task JARVIS-Sticky-2026-10-08-AltEgo-LinkedIn (repeats until DONE).
# Drag to move. Double-click opens the contact file. X closes for now. "DONE" removes the scheduled task.
# ASCII only on purpose: a BOM-less non-ASCII .ps1 turns into mojibake in Windows PowerShell 5.1.
# -Open is passed only by the companion task <taskName>-Open (logon / unlock / 07:00 triggers):
# it shows once per day, and never before 07:00. The 12:00 + 17:00 task runs without it and always shows.
param([switch]$Open)
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

$text = @"
TODAY (10/08) - 5 MIN - PRISM

Create the Alt. Ego LinkedIn page
linkedin.com/company/setup/new
-> Company

Name: Alt. Ego   URL: altdotego
Site: https://www.alt-ego.org
Industry: Technology, Information
  and Internet
Size 0-1 / Sole proprietorship
Logo: linkedin-page/out/...logo-400
Tick verify box -> Create page

Then tell JARVIS: cover + About next
Also: IG display name (in the app)

3-REEL CADENCE - BLOCKERS (10/08)
Day 1 can't start until all 3 clear:
1. Web deploy: fast-forward beta to
   integ/gtm-2026-10-08, then Render
   Manual Deploy (else ?via= counts 0)
2. @altdotego -> Professional account
   (IG: Settings > Account type and
   tools). No insights = no stats.
3. Post-pack folder doesn't exist:
   Downloads\altego-post-pack\
   Tell JARVIS: have PRISM export it.

DONE = LinkedIn page + all 3 above
Double-click = PAGE.md (all fields)
"@

$contact = 'C:\Users\lionelke\Downloads\JARVIS\os\altego\linkedin-page\PAGE.md'
$taskName = 'JARVIS-Sticky-2026-10-08-AltEgo-LinkedIn'
$openTask = $taskName + '-Open'

if ($Open) {
  $now = Get-Date
  if ($now.Hour -lt 7) { return }
  $stateDir = Join-Path $env:LOCALAPPDATA 'JARVIS\sticky-state'
  $stamp = Join-Path $stateDir ($openTask + '.last')
  $today = $now.ToString('yyyy-MM-dd')
  if ((Test-Path $stamp) -and ((Get-Content -Raw $stamp).Trim() -eq $today)) { return }
  New-Item -ItemType Directory -Force -Path $stateDir | Out-Null
  Set-Content -Path $stamp -Value $today -Encoding ASCII
}

$form = New-Object System.Windows.Forms.Form
$form.FormBorderStyle = 'None'
$form.TopMost = $true
$form.ShowInTaskbar = $true
$form.Text = 'JARVIS note'
$form.BackColor = [System.Drawing.Color]::FromArgb(255, 242, 171)
$form.Size = New-Object System.Drawing.Size(300, 610)
$wa = [System.Windows.Forms.Screen]::PrimaryScreen.WorkingArea
$form.StartPosition = 'Manual'
$form.Location = New-Object System.Drawing.Point(($wa.Right - 320), ($wa.Top + 20))

$label = New-Object System.Windows.Forms.Label
$label.Text = $text
$label.Font = New-Object System.Drawing.Font('Segoe UI', 9.5)
$label.ForeColor = [System.Drawing.Color]::FromArgb(40, 35, 10)
$label.Location = New-Object System.Drawing.Point(12, 12)
$label.Size = New-Object System.Drawing.Size(270, 565)
$form.Controls.Add($label)

$close = New-Object System.Windows.Forms.Label
$close.Text = 'X'
$close.Font = New-Object System.Drawing.Font('Segoe UI', 10, [System.Drawing.FontStyle]::Bold)
$close.ForeColor = [System.Drawing.Color]::FromArgb(120, 100, 30)
$close.Location = New-Object System.Drawing.Point(275, 4)
$close.Size = New-Object System.Drawing.Size(20, 20)
$close.Cursor = 'Hand'
$close.Add_Click({ $form.Close() })
$form.Controls.Add($close)
$close.BringToFront()

# DONE unregisters both tasks (timed + on-open) so neither can fire again, then closes.
$done = New-Object System.Windows.Forms.Label
$done.Text = 'DONE - stop showing this'
$done.Font = New-Object System.Drawing.Font('Segoe UI', 8.5, [System.Drawing.FontStyle]::Bold)
$done.ForeColor = [System.Drawing.Color]::FromArgb(30, 110, 50)
$done.AutoSize = $true
$done.Location = New-Object System.Drawing.Point(12, 582)
$done.Cursor = 'Hand'
$done.Add_Click({ foreach ($t in @($taskName, $openTask)) { try { Unregister-ScheduledTask -TaskName $t -Confirm:$false -ErrorAction Stop } catch {} }; $form.Close() })
$form.Controls.Add($done)
$done.BringToFront()

$script:drag = $false
$script:start = $null
$down = { $script:drag = $true; $script:start = [System.Windows.Forms.Cursor]::Position; $script:origin = $form.Location }
$move = { if ($script:drag) { $p = [System.Windows.Forms.Cursor]::Position; $form.Location = New-Object System.Drawing.Point(($script:origin.X + $p.X - $script:start.X), ($script:origin.Y + $p.Y - $script:start.Y)) } }
$up = { $script:drag = $false }
foreach ($c in @($form, $label)) { $c.Add_MouseDown($down); $c.Add_MouseMove($move); $c.Add_MouseUp($up) }

$open = { Start-Process notepad.exe -ArgumentList ('"' + $contact + '"') }
$label.Add_DoubleClick($open)
$form.Add_DoubleClick($open)

[void]$form.ShowDialog()

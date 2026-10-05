# Alt. Ego sticky note -- yellow, always on top, shown at login by Startup\AltEgo-beta-reminder.cmd.
# Drag to move. Double-click to open the full summary. X closes for now. "DONE" stops it coming back.
# ASCII only on purpose: a BOM-less non-ASCII .ps1 turns into mojibake in Windows PowerShell 5.1.
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

$text = @"
ALT. EGO - WHERE WE ARE (10/04)
LIVE: www.alt-ego.org  (share ONLY this)

DONE
- Deployed: Neon + Google sign-in + Render
- Domain live, secrets rotated, auto-deploy on
- Copy de-slopped, readable on phones
- No fake data; hexagon + full report
- Full journey tested on live, 0 errors
- No AI key: free scripted Mentor

YOUR MOVES
1. Send www.alt-ego.org to friends
2. Got an entity already? Tell PRISM
3. After launch: metrics role, daily
   npm run metrics:beta

Double-click = full summary
"@

$summary = 'C:\Users\lionelke\Downloads\JARVIS\os\altego\beta-launch\WHAT-WE-DID-2026-10-04.md'

$form = New-Object System.Windows.Forms.Form
$form.FormBorderStyle = 'None'
$form.TopMost = $true
$form.ShowInTaskbar = $true
$form.Text = 'Alt. Ego'
$form.BackColor = [System.Drawing.Color]::FromArgb(255, 242, 171)
$form.Size = New-Object System.Drawing.Size(330, 372)
$wa = [System.Windows.Forms.Screen]::PrimaryScreen.WorkingArea
$form.StartPosition = 'Manual'
$form.Location = New-Object System.Drawing.Point(($wa.Right - 350), ($wa.Top + 20))

$label = New-Object System.Windows.Forms.Label
$label.Text = $text
$label.Font = New-Object System.Drawing.Font('Segoe UI', 9.5)
$label.ForeColor = [System.Drawing.Color]::FromArgb(40, 35, 10)
$label.Location = New-Object System.Drawing.Point(12, 12)
$label.Size = New-Object System.Drawing.Size(300, 330)
$form.Controls.Add($label)

$close = New-Object System.Windows.Forms.Label
$close.Text = 'X'
$close.Font = New-Object System.Drawing.Font('Segoe UI', 10, [System.Drawing.FontStyle]::Bold)
$close.ForeColor = [System.Drawing.Color]::FromArgb(120, 100, 30)
$close.Location = New-Object System.Drawing.Point(305, 4)
$close.Size = New-Object System.Drawing.Size(20, 20)
$close.Cursor = 'Hand'
$close.Add_Click({ $form.Close() })
$form.Controls.Add($close)
$close.BringToFront()

# DONE removes the login launcher so the note stops coming back, then closes.
$startupFile = Join-Path ([Environment]::GetFolderPath('Startup')) 'AltEgo-beta-reminder.cmd'
$done = New-Object System.Windows.Forms.Label
$done.Text = 'DONE - stop showing this'
$done.Font = New-Object System.Drawing.Font('Segoe UI', 8.5, [System.Drawing.FontStyle]::Bold)
$done.ForeColor = [System.Drawing.Color]::FromArgb(30, 110, 50)
$done.AutoSize = $true
$done.Location = New-Object System.Drawing.Point(12, 346)
$done.Cursor = 'Hand'
$done.Add_Click({ if (Test-Path $startupFile) { Remove-Item $startupFile -Force }; $form.Close() })
$form.Controls.Add($done)
$done.BringToFront()

$script:drag = $false
$script:start = $null
$down = { $script:drag = $true; $script:start = [System.Windows.Forms.Cursor]::Position; $script:origin = $form.Location }
$move = { if ($script:drag) { $p = [System.Windows.Forms.Cursor]::Position; $form.Location = New-Object System.Drawing.Point(($script:origin.X + $p.X - $script:start.X), ($script:origin.Y + $p.Y - $script:start.Y)) } }
$up = { $script:drag = $false }
foreach ($c in @($form, $label)) { $c.Add_MouseDown($down); $c.Add_MouseMove($move); $c.Add_MouseUp($up) }

$open = { Start-Process notepad.exe -ArgumentList ('"' + $summary + '"') }
$label.Add_DoubleClick($open)
$form.Add_DoubleClick($open)

[void]$form.ShowDialog()

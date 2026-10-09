# OUTCRY sticky note -- yellow, always on top. Fired by scheduled task JARVIS-Sticky-2026-10-09-Unity-Decks (repeats until DONE).
# Drag to move. Double-click opens the decks README. X closes for now. "DONE" removes the scheduled task.
# ASCII only on purpose: a BOM-less non-ASCII .ps1 turns into mojibake in Windows PowerShell 5.1.
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

$text = @"
UNITY SPONSOR DECKS - OUTCRY

Ready in Downloads:
 - Markets Half-Day (Nasdaq) deck
 - Unity Trendsetters LA deck

Before either goes out:
1. OK the working title
   "The Other Side of the Tape"
2. Resume book benefit: keep only
   if the form collects consent
3. "Follows up at 30 days": cut
   if that survey won't run
4. What each tier pays for is my
   proposal, not Unity's ladder
5. John answers G0 (does Unity
   have a Nasdaq contact?) first
6. LA: fill date, venue, format

Double-click = README
"@

$contact = 'C:\Users\lionelke\Downloads\JARVIS\areas\unity\sponsor-decks\README.md'
$taskName = 'JARVIS-Sticky-2026-10-09-Unity-Decks'

$form = New-Object System.Windows.Forms.Form
$form.FormBorderStyle = 'None'
$form.TopMost = $true
$form.ShowInTaskbar = $true
$form.Text = 'JARVIS note'
$form.BackColor = [System.Drawing.Color]::FromArgb(255, 242, 171)
$form.Size = New-Object System.Drawing.Size(300, 450)
$wa = [System.Windows.Forms.Screen]::PrimaryScreen.WorkingArea
$form.StartPosition = 'Manual'
$form.Location = New-Object System.Drawing.Point(($wa.Right - 1280), ($wa.Top + 20))

$label = New-Object System.Windows.Forms.Label
$label.Text = $text
$label.Font = New-Object System.Drawing.Font('Segoe UI', 9.5)
$label.ForeColor = [System.Drawing.Color]::FromArgb(40, 35, 10)
$label.Location = New-Object System.Drawing.Point(12, 12)
$label.Size = New-Object System.Drawing.Size(270, 405)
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

# DONE unregisters the task so it can't fire again, then closes.
$done = New-Object System.Windows.Forms.Label
$done.Text = 'DONE - stop showing this'
$done.Font = New-Object System.Drawing.Font('Segoe UI', 8.5, [System.Drawing.FontStyle]::Bold)
$done.ForeColor = [System.Drawing.Color]::FromArgb(30, 110, 50)
$done.AutoSize = $true
$done.Location = New-Object System.Drawing.Point(12, 424)
$done.Cursor = 'Hand'
$done.Add_Click({ try { Unregister-ScheduledTask -TaskName $taskName -Confirm:$false -ErrorAction Stop } catch {}; $form.Close() })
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

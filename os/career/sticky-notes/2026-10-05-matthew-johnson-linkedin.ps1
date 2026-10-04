# Career sticky note -- yellow, always on top. Fired once by scheduled task JARVIS-Sticky-2026-10-05-MJohnson.
# Drag to move. Double-click opens the contact file. X closes for now. "DONE" removes the scheduled task.
# ASCII only on purpose: a BOM-less non-ASCII .ps1 turns into mojibake in Windows PowerShell 5.1.
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

$text = @"
TODAY (10/05) - 1 MINUTE

Matthew A. Johnson
Convertible Bonds Trader, UBS

1. Open your LinkedIn thread with him
2. Click his name, copy the profile URL
3. Paste it to JARVIS

Why: the tracker shows him as
"no usable address" until it has
the URL. Next touch is 11/01.

Double-click = his CRM file
"@

$contact = 'C:\Users\lionelke\Downloads\JARVIS\areas\network\contacts\matthew-a-johnson.md'
$taskName = 'JARVIS-Sticky-2026-10-05-MJohnson'

$form = New-Object System.Windows.Forms.Form
$form.FormBorderStyle = 'None'
$form.TopMost = $true
$form.ShowInTaskbar = $true
$form.Text = 'JARVIS note'
$form.BackColor = [System.Drawing.Color]::FromArgb(255, 242, 171)
$form.Size = New-Object System.Drawing.Size(300, 300)
$wa = [System.Windows.Forms.Screen]::PrimaryScreen.WorkingArea
$form.StartPosition = 'Manual'
$form.Location = New-Object System.Drawing.Point(($wa.Right - 320), ($wa.Top + 20))

$label = New-Object System.Windows.Forms.Label
$label.Text = $text
$label.Font = New-Object System.Drawing.Font('Segoe UI', 9.5)
$label.ForeColor = [System.Drawing.Color]::FromArgb(40, 35, 10)
$label.Location = New-Object System.Drawing.Point(12, 12)
$label.Size = New-Object System.Drawing.Size(270, 255)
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

# DONE unregisters the one-shot task so it can't fire again, then closes.
$done = New-Object System.Windows.Forms.Label
$done.Text = 'DONE - stop showing this'
$done.Font = New-Object System.Drawing.Font('Segoe UI', 8.5, [System.Drawing.FontStyle]::Bold)
$done.ForeColor = [System.Drawing.Color]::FromArgb(30, 110, 50)
$done.AutoSize = $true
$done.Location = New-Object System.Drawing.Point(12, 274)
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

# Alt. Ego beta reminder -- a yellow always-on-top sticky note. Drag to move, double-click the note to open the full checklist, X to close.
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

$text = @"
ALT. EGO - FINISH BETA DEPLOY
Friends launch Mon 10/05 (~45 min)

1. Google: Publish app + Create client
   (tab is open, project alt-ego-510506)
2. Run prod-db-setup.ps1
3. Render: blueprint, branch
   beta/friends-2026-10-05
4. smoke:auth on live URL (18/18)
5. Sign up yourself, then invite

Full steps: Desktop\ALT EGO - FINISH BETA DEPLOY.txt
GPT: paste the note only - no secrets/code
(double-click to open)
"@

$form = New-Object System.Windows.Forms.Form
$form.FormBorderStyle = 'None'
$form.TopMost = $true
$form.ShowInTaskbar = $true
$form.Text = 'Alt. Ego reminder'
$form.BackColor = [System.Drawing.Color]::FromArgb(255, 242, 171)
$form.Size = New-Object System.Drawing.Size(330, 322)
$wa = [System.Windows.Forms.Screen]::PrimaryScreen.WorkingArea
$form.StartPosition = 'Manual'
$form.Location = New-Object System.Drawing.Point(($wa.Right - 350), ($wa.Top + 20))

$label = New-Object System.Windows.Forms.Label
$label.Text = $text
$label.Font = New-Object System.Drawing.Font('Segoe UI', 9.5)
$label.ForeColor = [System.Drawing.Color]::FromArgb(40, 35, 10)
$label.Location = New-Object System.Drawing.Point(12, 12)
$label.Size = New-Object System.Drawing.Size(300, 280)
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

# "DONE" = deploy finished: remove the login launcher so the note stops coming back, then close.
$startupFile = Join-Path ([Environment]::GetFolderPath('Startup')) 'AltEgo-beta-reminder.cmd'
$done = New-Object System.Windows.Forms.Label
$done.Text = 'DONE - stop reminding'
$done.Font = New-Object System.Drawing.Font('Segoe UI', 8.5, [System.Drawing.FontStyle]::Bold)
$done.ForeColor = [System.Drawing.Color]::FromArgb(30, 110, 50)
$done.AutoSize = $true
$done.Location = New-Object System.Drawing.Point(12, 296)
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

$open = { Start-Process notepad.exe -ArgumentList ('"' + (Join-Path $HOME 'Desktop\ALT EGO - FINISH BETA DEPLOY.txt') + '"') }
$label.Add_DoubleClick($open)
$form.Add_DoubleClick($open)

[void]$form.ShowDialog()

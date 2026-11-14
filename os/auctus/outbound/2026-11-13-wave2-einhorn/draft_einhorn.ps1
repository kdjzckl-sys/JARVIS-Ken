param([switch]$Apply)
# $10MM+ wave 2 (signal-first): the one lead with a verified email gets a draft in the v2 shape
# (signal-specific subject, signal + value line, call ask inside the Calendly window, Auctus signature,
# address + unsubscribe). It goes into Drafts\Auctus send 1. Refuses if this address is already in
# Drafts, any Drafts subfolder, Outbox or Sent Items. Never sends. No -Apply = report only.
$ErrorActionPreference = 'Stop'
$to = 'gbotwinick@einhornlawyers.com'
$subject = 'After the Aronsohn Weiner combination'
$nl = "`r`n"
$body = "Hi Gary," + $nl + $nl +
  "I'm Kenneth Lionel and I run Auctus Systems & Ops, an AI consultancy in Hoboken. I saw Aronsohn Weiner joined the firm in July, along with the Hackensack office. " +
  "The slow part after a combination is usually two sets of files and staff re-keying the same client data, and that's exactly what we set AI up to do." + $nl + $nl +
  "Do you have 20 minutes on Friday at 2pm? If not, any open time is here: https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=outlook&utm_content=law" + $nl + $nl +
  "Best," + $nl + "Kenneth" + $nl + $nl + "--" + $nl +
  "Kenneth Lionel" + $nl + "Founder, Auctus Systems & Ops" + $nl + "AI consultancy for small and mid-market firms" + $nl +
  "auctussystemsops.com" + $nl + "923 Garden St, Apt 2, Hoboken, NJ 07030" + $nl +
  "If you'd rather not hear from me, reply and I won't email again."
$ns = (New-Object -ComObject Outlook.Application).GetNamespace('MAPI')
$drafts = $ns.GetDefaultFolder(16)
$folders = @($drafts, $ns.GetDefaultFolder(4), $ns.GetDefaultFolder(5)); foreach ($f in $drafts.Folders) { $folders += $f }
foreach ($f in $folders) { foreach ($it in $f.Items) { if (([string]$it.To + ' ' + [string]$it.Body.Substring(0, [Math]::Min(0, $it.Body.Length))).ToLower().Contains($to)) { Write-Output ("REFUSED: already in " + $f.Name + ": " + $it.Subject); exit 2 } } }
$dest = $null; foreach ($f in $drafts.Folders) { if ($f.Name -eq 'Auctus send 1') { $dest = $f } }
if (-not $dest) { throw 'Auctus send 1 folder missing' }
if ($Apply) {
  $m = $dest.Items.Add(0)
  $m.To = $to; $m.Subject = $subject; $m.BodyFormat = 1; $m.Body = $body; $m.Categories = 'Auctus outreach'
  $m.Save()
}
Write-Output ("drafted into 'Auctus send 1': $to  (apply=" + [bool]$Apply + ")  send 1 now: " + $dest.Items.Count + "  outbox: " + $ns.GetDefaultFolder(4).Items.Count)

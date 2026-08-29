import PhoneDialer from "@/components/dial/PhoneDialer";

export const dynamic = "force-dynamic";

export const metadata = {
  title: "Dial",
  // Full-bleed on iOS when saved to the home screen, so the browser chrome
  // stops eating the thumb zone the CALL button lives in.
  appleWebApp: { capable: true, statusBarStyle: "black-translucent" as const, title: "Dial" },
};

export const viewport = {
  width: "device-width",
  initialScale: 1,
  // Pinch-zoom stays ENABLED. An earlier version pinned maximumScale: 1 to stop
  // iOS zooming on input focus, but that also blocks a person from zooming a
  // phone number they cannot read — the accessibility cost is real and the
  // problem it solved is better fixed at the source: every input here uses a
  // 16px font, below which iOS auto-zooms and never zooms back out.
  themeColor: "#020617",
};

/**
 * /dial/phone — the handset half of the speed dialer.
 *
 * Kenneth calls from his own number, so the box never places a call. This page
 * exists to put the next number under his thumb the moment the last call ends:
 * tap to dial via a native `tel:` link, talk, tap the outcome, next number.
 *
 * Reached from the phone over Tailscale (the cockpit is served tailnet-only —
 * never enable Funnel). It mirrors the desk console's cursor when the desk is
 * driving, and drives its own when it isn't.
 */
export default function DialPhonePage() {
  return <PhoneDialer />;
}

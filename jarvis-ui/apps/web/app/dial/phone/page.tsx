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
  // The dial button and outcome grid are already thumb-sized; letting iOS
  // zoom them only ever mis-taps them mid-call.
  maximumScale: 1,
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

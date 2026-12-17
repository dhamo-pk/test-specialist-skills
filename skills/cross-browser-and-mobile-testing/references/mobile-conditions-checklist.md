# Mobile conditions checklist

## Network
- Offline at launch, offline mid-action: clear message, no lost input, retry works.
- Slow (400 ms latency, about 400 kbps): spinners shown, no double submit, timeouts surfaced.
- Flaky: switch Wi-Fi to cellular mid-request, recover without duplicate orders.

## Interruptions
- Incoming call, notification banner, alarm, low battery warning during a form or a payment.
- App switched away and back after 30 seconds and after 10 minutes: session valid or clean re-login, draft kept.
- Kill the app mid-flow and relaunch.

## Permissions
- Allow, deny once, deny and do not ask again, revoke in settings while app is open. Each path has a usable fallback and a way to reach settings.
- Precise versus approximate location; notifications opt-in timing.

## Orientation and layout
- Rotate on every key screen: state kept, no clipped content.
- Notch and safe areas, split screen, font size at largest setting, display zoom.

## Soft keyboard
- Focused input stays visible; submit button reachable; correct keyboard type (email, number); autofill and password manager work; return key action matches intent.

## Input and gestures
- Tap target at least 44 pt (iOS) or 48 dp (Android); no hover-only actions; swipe back does not lose data; pull to refresh does not double fetch.

## Background and resume
- Timers, uploads and media behave per platform rules; push opens the right screen from cold and warm start.

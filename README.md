# HashCore Flash Centre

**Independent cryptocurrency mining firmware — official public release.**

HashCore provides browser-based firmware installation for supported ESP32 mining hardware.

**[Launch the official HashCore Flash Centre](https://twitchraptorgaming91-blip.github.io/HashCore-Flash-Centre/)**

## Available firmware

| Hardware | Firmware |
| --- | --- |
| Standard ESP32 Rev3 | Cheetahcoin (CHTA) |
| Standard ESP32 Rev3 | DigiByte (DGB) |
| CYD ESP32 Rev3 | Triple Coin (CHTA, DGB and BTC) |

CYD-exclusive features include integrated coin switching, pool switching for all three coins, individual breathing LED colours and a unified configuration portal. Rev1 hardware is not supported by this Flash Centre.

## Installation

1. Open the Flash Centre using a desktop browser with Web Serial support.
2. Select your exact hardware and firmware.
3. Connect the device using a USB data cable, confirm the hardware and acknowledge possible data loss.
4. Follow the browser installation dialog.
5. For standard ESP32 Rev3, retrieve AP credentials using the separate USB credential reader immediately after flashing, before configuring Wi-Fi. For CYD, follow the on-screen setup instructions.

Fresh installation may erase existing settings. Hardware selection is manual; generic ESP32 chip detection cannot distinguish all supported board variants. Settings-preserving updates and factory recovery are not currently offered.

All three public releases have undergone real hardware installation and initial setup testing, including independent testing in the UK and Texas, USA. Extended stability testing and development continue.

## Privacy and security

- Public firmware binaries, manifests and SHA-256 checksum files are provided in this repository.
- The USB credential reader operates locally, without third-party scripts or network connections.
- GoatCounter provides website analytics on the homepage and installation page, not the USB credential page.
- Private owner firmware source, signing keys and private performance controls are not distributed here.
- The release checker verifies staged artifacts before deployment; the browser does not independently verify binary SHA-256 checksums.
- Installation uses ESP Web Tools v10. Only install firmware intended for your exact hardware.

## Development and release maintenance

Owner-only release preparation must use the exact approved public firmware, verified flash parameters and actual upload offsets. Hardware-test the merged image before publication. Never publish private firmware or signing material.

Run `python tools/check_releases.py` to verify the release catalog and staged artifacts, and `node --test tests/protocol.test.mjs` to test the USB protocol parser and simulated serial responses. These checks do not replace real hardware qualification.

For local website preview, run `python -m http.server 8080 --bind 127.0.0.1` from the repository root and open http://localhost:8080 in a compatible browser.

## Community

[HeliosPool](https://heliospool.com/) — community spotlight.

HashCore is an independent project. No pool affiliation is required for installation.

**HASHCORE — YOUR HARDWARE. YOUR HASHPOWER.**

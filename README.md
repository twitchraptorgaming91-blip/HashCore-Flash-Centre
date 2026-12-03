# HASHCORE Flash Centre — V1 foundation

Static black-and-gold website for ESP32 Rev3 CHTA, ESP32 Rev3 DGB and CYD Rev3 triple coin (CHTA/DGB/BTC). Rev1 is deliberately excluded. No mining firmware, signing keys, private controls or owner source are bundled. All three installation slots are locked until approved public binaries are supplied. The logo and board drawings are provisional original vector placeholders.

## Preview locally

Extract the ZIP, open a terminal in the extracted `HashCore-Flash-Centre-V1` directory and run:

```
python -m http.server 8080 --bind 127.0.0.1
```

On Windows, `py -m http.server 8080 --bind 127.0.0.1` also works. Open http://localhost:8080 in desktop Chrome or Edge. Do not just double-click index.html: the catalog needs HTTP and Web Serial requires a secure context (localhost is allowed). The credential reader needs a USB-connected compatible device. CYD instructions use the device screen. No public hosting is configured yet.

## Release preparation (owner only)

1. Compile the exact approved **public** firmware in PlatformIO. Confirm licensing behavior matches the intended public release; no private controls or keys. Confirm hardware, flash size/mode/frequency, partition layout, actual upload offsets, and CYD display-controller compatibility. Standard and CYD are both ESP32 and cannot safely be distinguished by generic chip-family detection. If separate CYD display binaries are needed, extend catalog and selector before publishing.
2. Use esptool merge-bin (or merge_bin in older esptool) with the actual PlatformIO upload addresses and verified flash parameters. Do not guess the offsets. The staging tool expects a merged binary starting at address 0 with the usual classic ESP32 bootloader at 0x1000, not an app-only firmware.bin. Hardware test that exact merged image before approving. The staging tool checks a minimal header and checksum, not complete flash safety or source content.
3. Calculate and record SHA256 of the tested artifact. Stage using e.g. `python tools/stage_release.py esp32-rev3-chta 1.0.0 PATH_TO_MERGED_BIN --sha256 EXPECTED_SHA256 --approve-public-hardware-tested`. This is an explicit owner approval step. Run `python tools/check_releases.py`. Never publish a private binary. The browser does not yet independently verify binary checksums. The checker is a pre-deployment guard.
4. Validate real fresh installation and serial credential retrieval (see docs/USB-PROTOCOL.md). Fresh install can erase settings. The web flasher only loads ESP Web Tools v10 from unpkg after an approved release and explicit confirmation; pin an exact tested version or self-host the audited library before public production. The credential page is separate and has no third-party script or network connection. Its protocol is proposed and may need adapting to actual firmware. USB serial reconnect is manual; no automatic post-flash handshake yet.
5. Test desktop Chrome/Edge on each exact supported board, first boot/AP setup, flash interruptions, and wrong board protection. V1 uses manual hardware confirmation, not automatic Rev3 or CYD detection. Do not advertise automatic detection. Do not enable update or factory recovery until partition-safe workflows are verified. No firmware update or recovery buttons are active in this build.
6. GitHub Pages: create a repository in your account, upload only public site files (index.html, style.css, app.js, flash.html, flash.js, credentials.html, credentials.js, protocol.js, releases.json, manifests/, firmware/, .nojekyll), then Settings > Pages > Deploy from a branch > main > root. Use HTTPS. Do not upload any private firmware or signing material. A public repository exposes its contents. No GitHub repository has been created or modified by this package.

## Reference
- ESP Web Tools: https://esphome.github.io/esp-web-tools/
- Espressif esptool: https://docs.espressif.com/projects/esptool/en/latest/esp32/

## Tests
`python tools/check_releases.py` verifies the catalog and any staged artifacts. `node --test tests/protocol.test.mjs` checks the serial parser and a simulated USB response. Browser smoke tests are separate from hardware validation. Nothing in this package has been flashed to a real device.

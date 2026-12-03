# HashCore USB credential contract (proposed V1)

This is a new integration contract, not a claim about the existing firmware. Check the public Rev3 builds first. CYD uses the existing screen flow and does not need this command for setup.

* UART 115200 8N1; LF or CRLF line endings.
* Host sends `HC_AP_INFO\n` on explicit user request. Firmware responds once with one line, for example (fictional values):

```
HC_AP_INFO {"v":1,"ssid":"HashCore-CHTA-A4B82C","password":"H7k9R2mX4pQ8","ip":"192.168.4.1"}
```

The parser accepts HashCore- or HashCore_ SSIDs up to 32 ASCII characters, 8–63 printable non-space ASCII password characters and IPv4. Adjust this contract if actual firmware uses another convention. Unrelated serial logs are ignored. No secrets in default boot logs, public API, remote telemetry, or diagnostics exports. Do not echo the command's response to any network channel. The device must return persisted credentials, not regenerate them. Use a hardware RNG and NVS storage; generate only if absent or following an explicitly requested reset. A serial command should only reveal AP setup credentials, never the home Wi-Fi password, wallet secrets or signing keys. Physical USB access is the trust boundary. Command handler should use bounded nonblocking input in the existing serial/service task, not the hashing hot path. Test with real AP first boot, reboot, Wi-Fi configured, recovery mode, and repeated USB connections. If AP is inactive, the UI must not imply it is running. The current reader does not start AP mode. No automatic hardware reset is requested by the reader, but USB UART circuitry may reset some boards on connect.

No owner APK, private firmware, or mining engine changes are included. Removing licence checks, if present, requires explicit review of public firmware and a separate release build.

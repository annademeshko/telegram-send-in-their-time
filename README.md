# Send in Their Time

[Русская версия](README.ru.md)

**Schedule a message in someone else's time zone — without doing the time-zone math.**

Telegram's existing schedule picker uses the sender's local time. If you want a colleague in New York to receive a message at 9 AM, you have to convert the time before scheduling it.

This independent Telegram iOS concept adds one optional row to the native schedule picker: **Their time**. The original time control becomes **My time**. Both values refer to the same moment.

<p align="center">
  <a href="media/Send_in_Their_Time.mp4"><img src="media/preview.jpg" alt="My time 16:00 and Their time 09:00 — native Telegram iOS" width="520"></a>
</p>

<p align="center"><b><a href="media/Send_in_Their_Time.mp4">Watch the 18.6-second demo</a></b> · <a href="media/time-editor.jpg">View the time editor</a></p>

## How it works

1. Hold Send and choose Schedule Message.
2. Keep the existing calendar and choose My time, or open Their time.
3. Choose a time zone in the existing searchable Telegram timezone selector. The selected instant does not change just by choosing a zone.
4. Set the recipient's local date and time using a native iOS wheel picker.
5. The two time values update together. Confirm using the sender's local time, consistent with the existing scheduled-message queue.

The additional row is optional. No location access or automatic recipient-location detection is required. Group and channel scheduling uses the label Other time. When the two zones have different calendar dates, the recipient-side subtitle includes the date.

## Implementation

- Swift, UIKit and Telegram's ComponentFlow.
- Reuses the native schedule sheet, date picker, glass menu and searchable timezone selection screen.
- Foundation Calendar and IANA TimeZone identifiers handle conversion, including daylight-saving offsets.
- A single absolute Date is the source of truth; changing either time updates the other.
- The existing schedule result continues to return one Unix timestamp. No new server API or message type is required.

The patch is independent of [Scheduled Chats](https://github.com/annademeshko/telegram-scheduled-chats).

## Repository

```
TelegramIntegration/
  ios/
    UPSTREAM_COMMIT
    install.py
    INTEGRATION.md
    patches/
      01-send-in-their-time.patch
tests/
  TimeZoneConversion.swift
  results.txt
media/
  Send_in_Their_Time.mp4
  preview.jpg
  time-editor.jpg
```

## Integrate

The pinned upstream is Telegram-iOS 13.5, commit [4334a025](https://github.com/TelegramMessenger/Telegram-iOS/tree/4334a025cfdfcbf10ed5d98d5f07914797e7c19f).

Run from this repository's directory:

```sh
git clone https://github.com/TelegramMessenger/Telegram-iOS.git ../Telegram-iOS
git -C ../Telegram-iOS checkout 4334a025cfdfcbf10ed5d98d5f07914797e7c19f
git -C ../Telegram-iOS submodule update --init --recursive
python3 TelegramIntegration/ios/install.py ../Telegram-iOS --check
python3 TelegramIntegration/ios/install.py ../Telegram-iOS
```

Follow the upstream compilation guide using your own local configuration. See [integration notes](TelegramIntegration/ios/INTEGRATION.md).

To run the standalone Foundation conversion checks:

```sh
swift tests/TimeZoneConversion.swift
```

## Verification and limitations

The original working version was compiled and recorded on an iPhone 17 Pro simulator (iOS 27.2) with Xcode 27.2. The demo shows selection of New York, changing the time to 09:00 and confirming at 16:00 in Kaliningrad during winter.

Five standalone conversion checks pass: preserving the instant on zone selection, conversion in both directions, crossing midnight, and a US/EU daylight-saving mismatch.

The published patch has been checked against the pinned upstream tree in an independent temporary Git index; all four changed Swift files pass frontend parsing. Recording-only hooks were removed. The cleaned independent patch has not been freshly built from a separate clone.

The recording uses fictional contacts and a local simulation of server acknowledgment, not a real Telegram account. Touch markers, key previews and device camera movements are editorial. Live delivery and cross-device behavior have not been verified. New UI strings are currently English. The chosen timezone is not persisted across picker sessions. Native repeating messages retain Telegram's existing interval semantics, rather than promising a fixed recipient-local wall-clock time across DST. The timezone editor can temporarily obscure the My time row; the local confirmation time remains visible.

## Author and license

Design and concept implementation by [Anna Demeshko](https://github.com/annademeshko).

An independent, unofficial concept based on [Telegram-iOS](https://github.com/TelegramMessenger/Telegram-iOS). The code patch is GPL v2 or later, consistent with Telegram-iOS. See [LICENSE](LICENSE). Upstream copyright and third-party notices remain applicable. The video demonstrates Telegram UI with fictional data; third-party visual assets are not relicensed.


# iOS integration

## Upstream

Telegram-iOS 13.5, commit `4334a025cfdfcbf10ed5d98d5f07914797e7c19f`. The original recording used Apple Silicon, Xcode 27.2, Bazel 9.2.0 and an iPhone 17 Pro simulator with iOS 27.2.

## Scope of the patch

| Module | Responsibility |
| --- | --- |
| ChatScheduleTimeController | Add optional recipient-side time and its native date/time editor; keep the local calendar and confirmation. |
| TimezoneSelectionScreen | Reuse the searchable native selector with a supplied IANA timezone list and common-city shortcuts. The original settings data source remains the default. |
| DatePickerNode | Retain per-instance calendar support from the tested implementation. |
| BUILD | Add the existing timezone-selector dependency. |

Both clocks are derived from one Date. Zone selection preserves that instant. Editing the other zone updates the date and local calendar. The recipient-side picker uses the selected IANA timezone, minimum and maximum dates. The existing completion API still receives `Int32(date.timeIntervalSince1970)` along with the native repeat and silent-posting options.

No Scheduled Chats patch, database migration, credentials, demo-account seed, recording automation, build cache or app binary is required.

## Installation

```sh
python3 TelegramIntegration/ios/install.py /path/to/Telegram-iOS --check
python3 TelegramIntegration/ios/install.py /path/to/Telegram-iOS
```

The check uses a temporary Git index at the exact pinned revision and does not change the working tree. Apply only to a separate checkout with the expected base. Follow the [upstream build instructions](https://github.com/TelegramMessenger/Telegram-iOS/blob/4334a025cfdfcbf10ed5d98d5f07914797e7c19f/README.md) using your own configuration and signing setup.

## Tests

```sh
swift tests/TimeZoneConversion.swift
```

These standalone Foundation assertions validate the conversion model, not end-to-end UI or server behavior. See [results](../../tests/results.txt).

The original modified app was compiled and the demo scenario recorded. The independently packaged patch applies cleanly and passes Swift parsing; the exact cleaned patch has not been freshly compiled.

## Remaining work

- End-to-end live scheduling, editing and rescheduling in an authorized test account.
- Full regression testing of the shared date picker and other schedule modes.
- Localization, accessibility and small-screen layout.
- Persistent recipient-zone metadata, if desired.
- Explicit policy for ambiguous or nonexistent DST wall times and repeating messages across offset changes.
- Avoid temporary overlap of the My time row when the recipient-side editor is expanded.

These are limitations of the concept, not claims of a production-ready feature.


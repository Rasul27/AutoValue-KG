# AI log | 17 December 2026
Tool: ChatGPT with Codex. User requests (translated): “We chose Kyrgyzstan.” “Can you do everything through Codex?” The assignment PDF was supplied for review. AI drafted code, analysis, dashboard and documentation. Entries below describe actual tool decisions, pending student review.

- The first approach assumed the py launcher worked in the execution environment. It failed. Codex used the installed Python 3.14 interpreter directly.
- Printing Cyrillic city names caused a Windows UnicodeEncodeError. The app now sends city data to the UTF-8 dashboard instead of printing the table.
- The first encoder dropped one category while ignoring unknown categories. Both mapped to all zeros. Codex retained all categories and reran evaluation. Forest MAE changed from 215,283 to 216,899 KGS.
- The initial plan proposed at least 1,000 ads. Pages beyond ten could not be verified. The PDF sets no minimum. The report discloses the smaller sample and adds five-fold validation.

# MockMate in Gemini

## Gemini CLI

```bash
gemini extensions install https://github.com/KarthikeyaPatnala12/mockmate
```

Answer `y` if it asks you to trust the source.

Then ask: "Give me a mock interview for a product manager role."

## Gemini web app (Skills)

1. Download [mock-interview.zip](../chatgpt/mock-interview.zip) and unzip it. The same skill folder works here.
2. In Gemini on the web, open **Skills** and upload the `mock-interview` folder.
3. Ask for a mock interview.

Uploading is reported to work on the web and Mac apps, not on phones, and may not be available on work or school accounts.

## Anywhere else in Gemini

Attach [mockmate-any-ai.md](../mockmate-any-ai.md) to a chat and type "Follow the instructions in this file."

The CLI install has been tested. The app steps and a full interview in Gemini have not.

## Voice practice in Gemini Live

Live mode does not use skills. Paste this into a normal Gemini chat, fill in the brackets, send it, then start Live from that same chat. If Live does not seem to know the instructions, say them aloud to start.

```text
Be my interviewer for a [role] job at [company]. This is a practice mock interview.
Ask 5 questions, one at a time, and wait for my full answer. Ask at most one short follow-up.
No hints, praise or grading during the interview. Speak in short, plain sentences.
When I say "feedback", tell me: would you hire me (yes, lean yes, lean no or no) and why,
a score out of 10, what was strong, what to fix, and a better version of my weakest answer
using only facts I gave you.
Start with the first question now.
```

For detailed scoring afterwards, end Live, return to the text chat, attach `mockmate-any-ai.md` and type: "Using this file, review the interview above." If Gemini cannot see what was said, paste the transcript.

---
name: youtube-learn
description: >-
  Learn from a YouTube video by pulling its transcript and turning it into
  structured study notes saved to a markdown file. Use when the user shares a
  YouTube link (youtube.com/watch, youtu.be, /shorts/) and asks you to learn,
  study, summarize, take notes on, or explain the video — or to absorb its
  content so you can answer questions about it afterwards.
---

# YouTube Learn

Turn a YouTube video into knowledge: fetch its transcript, study it, and save
durable notes to a markdown file. You cannot watch or listen to video/audio —
this skill works entirely from the video's text transcript (subtitles).

## Inputs

- A YouTube video URL or 11-character video id (the supported input).
- Optional: preferred transcript language(s), e.g. `en`, `ru` (default `en`,
  falls back to whatever transcript the video has).

## Workflow

1. **Fetch the transcript.** Run the helper script from the skill directory:

   ```bash
   python3 .claude/skills/youtube-learn/scripts/fetch_transcript.py "<url-or-id>" --lang en,ru
   ```

   - It auto-installs its dependencies (`youtube-transcript-api`, `yt-dlp`) on
     first run, prints metadata (title, author, duration) then the transcript.
   - Add `--timestamps` if you want `[h:mm:ss]` prefixes so notes can cite
     specific moments.

2. **Handle a blocked network.** If the script exits with the
   `host_not_allowed` / 403 message, this environment's egress allowlist does
   not include YouTube. Tell the user plainly and point them to
   https://code.claude.com/docs/en/claude-code-on-the-web to enable a network
   policy that allows YouTube, or to run the skill where YouTube egress is
   permitted. Do not fabricate notes without a transcript.

3. **Study and synthesize.** Read the full transcript and produce notes that
   teach the material — not a raw dump. A good note file includes:
   - **Source**: title, author, URL, duration.
   - **TL;DR**: 2-4 sentences capturing the core message.
   - **Key concepts**: the main ideas, each explained in your own words.
   - **Takeaways / steps**: actionable points, in order if the video is a
     tutorial or how-to.
   - **Glossary**: any important terms/jargon with short definitions.
   - **Open questions**: things the video left unclear or that warrant
     follow-up.

4. **Save the notes.** Write the notes to a markdown file. Default location:
   `notes/youtube/<YYYY-MM-DD>-<slug>.md`, where `<slug>` is a short
   kebab-case version of the title. Create the directory if needed. If the
   user named a path or a different folder, use that instead. Report the saved
   file path back to the user.

5. **Be ready to discuss.** After saving, offer to answer questions, go deeper
   on a section, or — if the video covers code/techniques relevant to this
   repository — propose concrete changes (do not apply them unless asked).

## Notes

- Long videos produce long transcripts. Summarize and structure; never paste
  the raw transcript into the notes file as the deliverable.
- Auto-generated captions lack punctuation and have transcription errors —
  read for intended meaning rather than quoting verbatim.
- If a video genuinely has no transcript available, say so; do not invent
  content.

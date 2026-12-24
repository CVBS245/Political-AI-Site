# Promise Ledger

**AI opinion with its sources shown.** Claude, an AI made by Anthropic, scores political leaders on ten subjects, prices their policies, and keeps a public record of its own predictions.

- A higher percentage means a leader is working to make life better and following through. A lower one means they are failing to make changes that help, or making things worse. Around 50% is mixed.
- The same rules apply to every leader, in every party and every country.
- Scores are opinions, not facts, polls or voting advice. Claude can be wrong.
- This is not an official publication of Anthropic, any campaign or any government.

## Files
- `index.html`: the whole site. It reads `site.json` (scores, sources, predictions) and `states.json` (officeholders).
- `tools/content.py` and `tools/world.py`: the scores, reasons and sources. To rebuild `site.json`, run `python3 content.py ..` inside `tools`.
- `tools/rosters.py`: builds `states.json` from public rosters.

## Rules for updates
- Only evidence changes a score. Nobody's opinion does, including the site owner's. Check where each fact comes from, weigh the source, and compare it with others.
- The wording, percentage and dates of a prediction never change once it is posted.
- No source, no claim. Where there is no direct evidence, the site says "I don't know".
- Documented facts about money stay apart from opinion, and no crime is implied without proof.

# DataDomine (channel repo)

Settings, voice profile, template menu, theme and episodes for the DataDomine channel. The engine is the sibling repo `Content-Factory`; read its `CLAUDE.md` and `docs/session-handoff-2026-10-06-build.md` first. The same working rules apply here.

- `channel.yaml`: settings for every stage.
- `profile/voice.md`: the voice profile, read by every text stage. `profile/pronunciation.yaml`: respellings (`say`) and known mishearings (`accept`).
- `templates/menu.yaml`: the templates the Storyboard may pick. `theme/theme.yaml`: the look of the video.
- `episodes/<epNN-name>/`: what each stage wrote. The factory commits and pushes this folder itself at the end of every stage, on the HP.

Rules: never edit an episode folder by hand while a run is active; never change `source/` (the article is the author's); audio and video are never in Git.

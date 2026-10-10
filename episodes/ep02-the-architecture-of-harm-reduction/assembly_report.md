# Assembly: dd-ep02

- **Rough cut:** 11:49 (29.6 MB): `factory/media/datadomine/ep02-the-architecture-of-harm-reduction/assembly/rough_cut.mp4` on the HP
- **Made of:** intro 4.0 s, narration 11:08, sponsor card 5.0 s, closing cards 32.0 s; 78 clips
- **Captions:** 165 (`captions.srt`, in this folder and in the package)
- **Resolve package:** 2.34 GB in `factory/media/datadomine/ep02-the-architecture-of-harm-reduction/package/` on the HP: ProRes 422 clips, narration, captions, timeline.otio

## Flags (1)

- Stand-in narration: this cut is for review, not for publishing.

## Watch the rough cut on the Mac

```
scp hp:factory/media/datadomine/ep02-the-architecture-of-harm-reduction/assembly/rough_cut.mp4 ~/visual-tests/ && open ~/visual-tests/rough_cut.mp4
```

## Bring the Resolve package to the Mac

```
mkdir -p "/Users/raakshus./Movies/Factory/dd-ep02" && rsync -a --progress hp:factory/media/datadomine/ep02-the-architecture-of-harm-reduction/package/ "/Users/raakshus./Movies/Factory/dd-ep02/"
```

Then follow `README.txt` in that folder (project settings first, then File > Import > Timeline).

When the copy is on the Mac, prove it is identical (this prints nothing when the two match), and only then clean up the HP:

```
rsync -anci hp:factory/media/datadomine/ep02-the-architecture-of-harm-reduction/package/ "/Users/raakshus./Movies/Factory/dd-ep02/"
ssh hp 'rm -rf ~/factory/media/datadomine/ep02-the-architecture-of-harm-reduction/package ~/factory/media/datadomine/ep02-the-architecture-of-harm-reduction/assembly'
```

## Edit list

| At | Beat | Template | Length |
|---|---|---|---|
| 0:00 | B001 | brand_intro_outro | 4.0 s |
| 0:04 | B002 | event | 9.4 s |
| 0:13 | B003 | number | 12.6 s |
| 0:26 | B004 | statement | 9.1 s |
| 0:35 | B005 | diagram | 7.2 s |
| 0:42 | B006 | slot | 6.0 s |
| 0:48 | B007 | chapter_card | 2.5 s |
| 0:50 | B008 | slot | 5.9 s |
| 0:56 | B009 | slot | 5.3 s |
| 1:02 | B010 | statement | 10.2 s |
| 1:12 | B011 | comparison | 9.1 s |
| 1:21 | B012 | statement | 13.0 s |
| 1:34 | B013 | comparison | 7.5 s |
| 1:41 | B014 | ranking | 7.4 s |
| 1:49 | B015 | diagram | 7.9 s |
| 1:57 | B016 | comparison | 14.1 s |
| 2:11 | B017 | statement | 9.8 s |
| 2:21 | B018 | chapter_card | 2.5 s |
| 2:23 | B019 | statement | 10.9 s |
| 2:34 | B020 | slot | 7.2 s |
| 2:41 | B021 | comparison | 5.3 s |
| 2:47 | B022 | statement | 3.8 s |
| 2:50 | B023 | ranking | 7.1 s |
| 2:58 | B024 | statement | 12.5 s |
| 3:10 | B025 | statement | 12.4 s |
| 3:22 | B026 | statement | 13.5 s |
| 3:36 | B027 | diagram | 8.7 s |
| 3:45 | B028 | statement | 14.1 s |
| 3:59 | B029 | statement | 15.9 s |
| 4:15 | B030 | statement | 17.9 s |
| 4:33 | B031 | sponsor_card | 5.0 s |
| 4:38 | B032 | chapter_card | 2.5 s |
| 4:40 | B033 | event | 12.2 s |
| 4:52 | B034 | slot | 5.7 s |
| 4:58 | B035 | statement | 16.1 s |
| 5:14 | B036 | statement | 12.7 s |
| 5:27 | B037 | statement | 14.3 s |
| 5:41 | B038 | statement | 10.8 s |
| 5:52 | B039 | comparison | 11.7 s |
| 6:04 | B040 | statement | 17.0 s |
| 6:21 | B041 | statement | 11.8 s |
| 6:32 | B042 | chapter_card | 2.5 s |
| 6:35 | B043 | statement | 5.5 s |
| 6:40 | B044 | statement | 14.0 s |
| 6:54 | B045 | statement | 11.5 s |
| 7:06 | B046 | diagram | 8.7 s |
| 7:15 | B047 | slot | 8.9 s |
| 7:23 | B048 | comparison | 15.0 s |
| 7:38 | B049 | statement | 5.6 s |
| 7:44 | B050 | diagram | 13.8 s |
| 7:58 | B051 | statement | 6.4 s |
| 8:04 | B052 | diagram | 9.8 s |
| 8:14 | B053 | chapter_card | 2.5 s |
| 8:16 | B054 | number | 7.2 s |
| 8:24 | B055 | number | 6.6 s |
| 8:30 | B056 | event | 6.6 s |
| 8:37 | B057 | statement | 8.2 s |
| 8:45 | B058 | slot | 5.5 s |
| 8:50 | B059 | slot | 12.3 s |
| 9:03 | B060 | diagram | 10.0 s |
| 9:13 | B061 | statement | 11.1 s |
| 9:24 | B062 | slot | 6.7 s |
| 9:31 | B063 | event | 11.1 s |
| 9:42 | B064 | statement | 7.0 s |
| 9:49 | B065 | comparison | 7.5 s |
| 9:56 | B066 | statement | 10.5 s |
| 10:07 | B067 | chapter_card | 2.5 s |
| 10:09 | B068 | statement | 15.6 s |
| 10:25 | B069 | comparison | 8.8 s |
| 10:33 | B070 | statement | 7.0 s |
| 10:40 | B071 | statement | 8.5 s |
| 10:49 | B072 | statement | 5.2 s |
| 10:54 | B073 | ranking | 18.5 s |
| 11:13 | B074 | statement | 4.1 s |
| 11:17 | B075 | source_card | 8.0 s |
| 11:25 | B076 | source_card | 8.0 s |
| 11:33 | B077 | source_card | 8.0 s |
| 11:41 | B078 | end_screen | 8.0 s |

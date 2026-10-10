# Assembly: dd-ep02

- **Rough cut:** 11:49 (28.7 MB): `factory/media/datadomine/ep02-the-architecture-of-harm-reduction/assembly/rough_cut.mp4` on the HP
- **Made of:** intro 4.0 s, narration 11:08, sponsor card 5.0 s, closing cards 32.0 s; 81 clips
- **Captions:** 165 (`captions.srt`, in this folder and in the package)
- **Resolve package:** 2.23 GB in `factory/media/datadomine/ep02-the-architecture-of-harm-reduction/package/` on the HP: ProRes 422 clips, narration, captions, timeline.otio

## Flags (2)

- Stand-in narration: this cut is for review, not for publishing.
- 9 beats are placeholder cards.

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
| 0:04 | B002 | event_card | 9.4 s |
| 0:13 | B003 | big_number | 12.6 s |
| 0:26 | B004 | thesis_card | 9.1 s |
| 0:35 | B005 | concept_diagram | 7.2 s |
| 0:42 | B006 | kinetic_text | 6.0 s |
| 0:48 | B007 | chapter_card | 2.5 s |
| 0:50 | B008 | placeholder_card | 11.2 s |
| 1:02 | B009 | thesis_card | 14.7 s |
| 1:16 | B010 | concept_diagram | 8.7 s |
| 1:25 | B011 | architecture_evolve | 9.0 s |
| 1:34 | B012 | concept_diagram | 7.5 s |
| 1:41 | B013 | role_triptych | 7.4 s |
| 1:49 | B014 | concept_diagram | 7.9 s |
| 1:57 | B015 | kinetic_text | 6.9 s |
| 2:04 | B016 | kinetic_text | 7.2 s |
| 2:11 | B017 | thesis_card | 9.8 s |
| 2:21 | B018 | chapter_card | 2.5 s |
| 2:23 | B019 | placeholder_card | 10.9 s |
| 2:34 | B020 | placeholder_card | 7.2 s |
| 2:41 | B021 | concept_diagram | 5.3 s |
| 2:47 | B022 | kinetic_text | 3.8 s |
| 2:50 | B023 | architecture_evolve | 7.1 s |
| 2:58 | B024 | thesis_card | 12.5 s |
| 3:10 | B025 | concept_diagram | 12.4 s |
| 3:22 | B026 | concept_diagram | 13.5 s |
| 3:36 | B027 | placeholder_card | 8.7 s |
| 3:45 | B028 | placeholder_card | 14.1 s |
| 3:59 | B029 | thesis_card | 15.9 s |
| 4:15 | B030 | process_flow | 17.9 s |
| 4:33 | B031 | sponsor_card | 5.0 s |
| 4:38 | B032 | chapter_card | 2.5 s |
| 4:40 | B033 | event_card | 7.1 s |
| 4:47 | B034 | event_card | 5.1 s |
| 4:52 | B035 | placeholder_card | 5.7 s |
| 4:58 | B036 | placeholder_card | 16.1 s |
| 5:14 | B037 | placeholder_card | 12.7 s |
| 5:27 | B038 | concept_diagram | 14.3 s |
| 5:41 | B039 | event_card | 10.8 s |
| 5:52 | B040 | concept_diagram | 11.7 s |
| 6:04 | B041 | concept_diagram | 10.1 s |
| 6:14 | B042 | architecture_evolve | 18.7 s |
| 6:32 | B043 | chapter_card | 2.5 s |
| 6:35 | B044 | thesis_card | 5.5 s |
| 6:40 | B045 | concept_diagram | 14.0 s |
| 6:54 | B046 | event_card | 5.3 s |
| 7:00 | B047 | document_highlight | 14.9 s |
| 7:15 | B048 | kinetic_text | 8.9 s |
| 7:23 | B049 | event_card | 6.1 s |
| 7:29 | B050 | concept_diagram | 9.0 s |
| 7:38 | B051 | thesis_card | 5.6 s |
| 7:44 | B052 | process_flow | 13.8 s |
| 7:58 | B053 | big_number | 6.4 s |
| 8:04 | B054 | architecture_evolve | 9.8 s |
| 8:14 | B055 | chapter_card | 2.5 s |
| 8:16 | B056 | big_number | 7.2 s |
| 8:24 | B057 | big_number | 6.6 s |
| 8:30 | B058 | event_card | 6.6 s |
| 8:37 | B059 | thesis_card | 8.2 s |
| 8:45 | B060 | kinetic_text | 5.5 s |
| 8:50 | B061 | concept_diagram | 12.3 s |
| 9:03 | B062 | architecture_evolve | 10.0 s |
| 9:13 | B063 | concept_diagram | 11.1 s |
| 9:24 | B064 | kinetic_text | 6.7 s |
| 9:31 | B065 | event_card | 11.1 s |
| 9:42 | B066 | thesis_card | 7.0 s |
| 9:49 | B067 | process_flow | 7.5 s |
| 9:56 | B068 | thesis_card | 10.5 s |
| 10:07 | B069 | chapter_card | 2.5 s |
| 10:09 | B070 | event_card | 8.4 s |
| 10:17 | B071 | kinetic_text | 7.2 s |
| 10:25 | B072 | concept_diagram | 8.8 s |
| 10:33 | B073 | concept_diagram | 7.0 s |
| 10:40 | B074 | thesis_card | 8.5 s |
| 10:49 | B075 | kinetic_text | 5.2 s |
| 10:54 | B076 | role_triptych | 18.5 s |
| 11:13 | B077 | placeholder_card | 4.1 s |
| 11:17 | B078 | source_card | 8.0 s |
| 11:25 | B079 | source_card | 8.0 s |
| 11:33 | B080 | source_card | 8.0 s |
| 11:41 | B081 | end_screen | 8.0 s |

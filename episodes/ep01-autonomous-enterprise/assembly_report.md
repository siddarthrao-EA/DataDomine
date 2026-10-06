# Assembly: dd-ep01

- **Rough cut:** 11:09 (26.9 MB): `factory/media/datadomine/ep01-autonomous-enterprise/assembly/rough_cut.mp4` on the HP
- **Made of:** intro 4.0 s, narration 10:36, sponsor card 5.0 s, closing cards 24.0 s; 70 clips
- **Captions:** 155 (`captions.srt`, in this folder and in the package)
- **Resolve package:** 2.45 GB in `factory/media/datadomine/ep01-autonomous-enterprise/package/` on the HP: ProRes 422 clips, narration, captions, timeline.otio

## Flags (2)

- Stand-in narration: this cut is for review, not for publishing.
- 7 beats are placeholder cards.

## Watch the rough cut on the Mac

```
scp hp:factory/media/datadomine/ep01-autonomous-enterprise/assembly/rough_cut.mp4 ~/visual-tests/ && open ~/visual-tests/rough_cut.mp4
```

## Bring the Resolve package to the Mac

```
mkdir -p "/Users/raakshus./Movies/Factory/dd-ep01" && rsync -a --progress hp:factory/media/datadomine/ep01-autonomous-enterprise/package/ "/Users/raakshus./Movies/Factory/dd-ep01/"
```

Then follow `README.txt` in that folder (project settings first, then File > Import > Timeline).

When the copy is on the Mac, prove it is identical (this prints nothing when the two match), and only then clean up the HP:

```
rsync -anci hp:factory/media/datadomine/ep01-autonomous-enterprise/package/ "/Users/raakshus./Movies/Factory/dd-ep01/"
ssh hp 'rm -rf ~/factory/media/datadomine/ep01-autonomous-enterprise/package ~/factory/media/datadomine/ep01-autonomous-enterprise/assembly'
```

## Edit list

| At | Beat | Template | Length |
|---|---|---|---|
| 0:00 | B001 | brand_intro_outro | 4.0 s |
| 0:04 | B002 | big_number | 9.9 s |
| 0:13 | B003 | big_number | 5.6 s |
| 0:19 | B004 | quote_card | 7.8 s |
| 0:27 | B005 | kinetic_text | 4.5 s |
| 0:31 | B006 | thesis_card | 8.7 s |
| 0:40 | B007 | placeholder_card | 6.7 s |
| 0:47 | B008 | figure_frame | 25.1 s |
| 1:12 | B009 | chapter_card | 2.5 s |
| 1:14 | B010 | kinetic_text | 3.0 s |
| 1:17 | B011 | quote_card | 7.4 s |
| 1:25 | B012 | placeholder_card | 12.0 s |
| 1:37 | B013 | thesis_card | 8.0 s |
| 1:45 | B014 | concept_diagram | 13.6 s |
| 1:58 | B015 | kinetic_text | 6.8 s |
| 2:05 | B016 | placeholder_card | 5.0 s |
| 2:10 | B017 | concept_diagram | 4.9 s |
| 2:15 | B018 | kinetic_text | 5.6 s |
| 2:21 | B019 | chapter_card | 2.5 s |
| 2:23 | B020 | concept_diagram | 6.9 s |
| 2:30 | B021 | figure_diagram | 59.7 s |
| 3:30 | B022 | concept_diagram | 8.3 s |
| 3:38 | B023 | thesis_card | 6.6 s |
| 3:45 | B024 | document_highlight | 11.5 s |
| 3:56 | B025 | concept_diagram | 7.9 s |
| 4:04 | B026 | thesis_card | 9.4 s |
| 4:14 | B027 | sponsor_card | 5.0 s |
| 4:19 | B028 | chapter_card | 2.5 s |
| 4:21 | B029 | figure_diagram | 51.9 s |
| 5:13 | B030 | placeholder_card | 8.4 s |
| 5:21 | B031 | concept_diagram | 6.0 s |
| 5:27 | B032 | kinetic_text | 6.8 s |
| 5:34 | B033 | placeholder_card | 9.8 s |
| 5:44 | B034 | architecture_evolve | 7.9 s |
| 5:52 | B035 | concept_diagram | 7.4 s |
| 5:59 | B036 | thesis_card | 8.1 s |
| 6:07 | B037 | chapter_card | 2.5 s |
| 6:10 | B038 | thesis_card | 6.7 s |
| 6:16 | B039 | kinetic_text | 6.2 s |
| 6:23 | B040 | concept_diagram | 24.9 s |
| 6:48 | B041 | figure_frame | 11.3 s |
| 6:59 | B042 | event_card | 9.9 s |
| 7:09 | B043 | cost_accumulator | 19.5 s |
| 7:28 | B044 | cost_accumulator | 11.7 s |
| 7:40 | B045 | process_flow | 8.8 s |
| 7:49 | B046 | role_triptych | 10.1 s |
| 7:59 | B047 | chapter_card | 2.5 s |
| 8:01 | B048 | concept_diagram | 8.1 s |
| 8:09 | B049 | process_flow | 5.0 s |
| 8:14 | B050 | concept_diagram | 16.0 s |
| 8:30 | B051 | kinetic_text | 5.8 s |
| 8:36 | B052 | concept_diagram | 6.0 s |
| 8:42 | B053 | placeholder_card | 8.9 s |
| 8:51 | B054 | kinetic_text | 7.4 s |
| 8:59 | B055 | architecture_evolve | 13.6 s |
| 9:12 | B056 | thesis_card | 8.0 s |
| 9:20 | B057 | role_triptych | 19.6 s |
| 9:40 | B058 | chapter_card | 2.5 s |
| 9:42 | B059 | big_number | 9.1 s |
| 9:51 | B060 | architecture_evolve | 7.9 s |
| 9:59 | B061 | concept_diagram | 6.1 s |
| 10:05 | B062 | kinetic_text | 4.9 s |
| 10:10 | B063 | concept_diagram | 6.5 s |
| 10:17 | B064 | placeholder_card | 8.1 s |
| 10:25 | B065 | role_triptych | 8.0 s |
| 10:33 | B066 | concept_diagram | 8.8 s |
| 10:42 | B067 | kinetic_text | 2.9 s |
| 10:45 | B068 | source_card | 8.0 s |
| 10:53 | B069 | source_card | 8.0 s |
| 11:01 | B070 | end_screen | 8.0 s |

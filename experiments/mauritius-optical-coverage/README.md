# Replay the Mauritius eligibility audit

Source: [S130](../../SOURCES.md#s130-mauritius-sparring). No original files distributed. Download the following from the authors' archive to a directory outside the clone:

- [localization_optical_dataset.csv](https://cian.lis-lab.fr/pub/CIANSCAPE/JASA_Physeter_VocalSparring/01_data/ground_truth_optical/localization_optical_dataset.csv), SHA256 d7c86ff2832a5c3777c3b135004bed99ab81ace0bc2335252e6291b98d7edf9d.
- [Data dictionary](https://cian.lis-lab.fr/pub/CIANSCAPE/JASA_Physeter_VocalSparring/02_notebooks/README.md), read for field definitions.
- From [03_videos](https://cian.lis-lab.fr/pub/CIANSCAPE/JASA_Physeter_VocalSparring/03_videos/): the four explicitly named clips whose hashes are in `video-grid.py`.

Python 3.11+ standard library plus ffmpeg/ffprobe for frame extraction. From repository root, where `SOURCE_DIR` is the directory of originals and `FRAME_DIR` is a separate disposable directory, run:

```sh
python3 -I experiments/mauritius-optical-coverage/coverage.py "$SOURCE_DIR/localization_optical_dataset.csv" > /tmp/coverage-output.txt
diff -u experiments/mauritius-optical-coverage/coverage.txt /tmp/coverage-output.txt
python3 -I experiments/mauritius-optical-coverage/video-grid.py "$SOURCE_DIR" "$FRAME_DIR"
```

Expect an empty diff, and scene 3/4/8/9 with 8/11/11/8 frame images respectively. The script checks exact source hashes. Aggregate the original review decisions in `video-grid-review.csv`, excluding names and inferred movement. Manual visual labels are model-based conservative judgments, not machine measurements or independent verification. Use the text in `plan.md` to re-annotate the sampled frames, rather than treating these decisions as gold labels. The grid is not on the detector clock. Never publish extracted frames without verified rights.

[Result and limits](../../theories/current/mauritius-optical-coverage.md).

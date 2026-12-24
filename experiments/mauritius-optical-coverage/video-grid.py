"""Verify the released clips and extract the fixed-grid frames locally."""
import hashlib, math, pathlib, subprocess, sys
clips = [
    (3, "Session081356_Scene3_Tracks3-4.mp4", "e8f2be308596252302350a09fa222afa7b73bb8bb0ac59cfc3ada2883891c12d"),
    (4, "Session081356_Scene4_Tracks5-6.mp4", "19f31fb29bcdb37ddfec68e4e9b8291a3fe65c62d5b591817498083d2263c4ae"),
    (8, "Session085452_Scene8_Tracks8-9.mp4", "d3fdcf295d52be5bce9dad1dfa62772fa7f3a285abd40ad3ea6986553021de04"),
    (9, "Session085452_Scene9_Tracks10-11.mp4", "3d657e1ce0ef05ad21931e4e0f8d8f678cb02ee91e28b38cc4635ce2a0aa8f37"),
]
source, dest = map(pathlib.Path, sys.argv[1:3])
dest.mkdir(parents=True, exist_ok=True)
for scene, name, expected in clips:
    f = source / name
    assert hashlib.sha256(f.read_bytes()).hexdigest() == expected, name
    duration = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(f)]))
    times = list(range(1, math.floor(duration - 1) + 1, 2))
    print(scene, duration, times)
    for t in times:
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",str(f),"-frames:v","1","-vf","scale=800:-1",str(dest/f"grid_scene{scene}_{t:02}.jpg")], check=True)

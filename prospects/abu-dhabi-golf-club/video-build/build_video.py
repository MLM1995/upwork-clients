"""Builds the Abu Dhabi Golf Club proposal video (4:59) from 12 slides + narration.
Usage: python build_video.py <narration.mp3> <output.mp4>   (needs ffmpeg on PATH)"""
import os, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
audio, out = sys.argv[1], sys.argv[2]
durs = [18.715, 15.500, 36.157, 38.088, 33.248, 18.474, 22.515, 24.962, 24.374, 34.375, 19.215, 13.249]
tmp = tempfile.mkdtemp()
lst = os.path.join(tmp, "list.txt")
with open(lst, "w") as f:
    for i, d in enumerate(durs, 1):
        fr = round(d * 25); fo = max(0, d - 0.35)
        clip = os.path.join(tmp, f"v{i:02d}.mp4")
        vf = (f"scale=1280:720:flags=lanczos,format=yuv420p,loop=loop={fr}:size=1:start=0,"
              f"setpts=N/25/TB,fade=t=in:st=0:d=0.35,fade=t=out:st={fo}:d=0.35")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(here, f"slide-{i:02d}.png"), "-vf", vf,
                        "-r", "25", "-frames:v", str(fr), "-c:v", "libx264", "-preset", "veryfast",
                        "-tune", "stillimage", "-crf", "18", clip], check=True)
        f.write(f"file '{clip.replace(os.sep, '/')}'\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-i", audio,
                "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out], check=True)
print("OK", out)

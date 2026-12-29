import json, subprocess, os
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
DUR = json.load(open('/tmp/pk-dur.json'))
SRC = 'ppt/Plant-Kingdom-NCERT-Lecture.mp4'
t = 2.5  # intro card
for i, d in enumerate(DUR):
    out = f'audio/lectures/plant-kingdom-v1-video-{i+1:02d}.mp4'
    cmd = [FF,'-y','-ss',f'{t:.2f}','-t',f'{d:.2f}','-i',SRC,'-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-ar','44100',out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    assert r.returncode==0, r.stderr[-400:]
    print(f"seg {i+1:02d} start={t:.1f} len={d} -> {os.path.getsize(out)//1024}KB")
    t += d + 0.5
print('segments done, end at', round(t,1))

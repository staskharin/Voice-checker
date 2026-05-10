from pygame import *
import sounddevice as sd

fs = 44100
chunk = 1024

width = 800
height = 400

init()
screen = display.set_mode((width, height))
clock = time.Clock()
data = [0.0] * chunk

def audio_call_back(indata, frames, time_info, status):
    global data 
    if status:
        print(status)
    data = [sample * (height // 2) for sample in indata[:,0].tolist()]

stream = sd.InputStream(
    callback = audio_call_back,
    channels = 1,
    samplerate= fs,
    blocksize = chunk,
    dtype = "float32"
)

stream.start()
running = True
while running:
    for i in event.get():
        if i.type == QUIT:
            running = False
    screen.fill((255,255,255))
    points = []
    for i, sample in enumerate(data):
        x = int(i * width / chunk)
        y = int(height / 2 + sample)
        points.append((x, y))
    if len(points) > 1 :
        draw.lines(screen,(0,255,0), False, points, 2)
    display.update()
    clock.tick(60)

stream.stop()
quit()
import wave, struct, math

framerate = 44100
duration = 3
freq = 440

with wave.open('music/track1.wav', 'w') as f:
    f.setnchannels(1)
    f.setsampwidth(2)
    f.setframerate(framerate)

    for i in range(int(framerate * duration)):
        value = int(32767 * 0.5 * math.sin(2 * math.pi * freq * i / framerate))
        f.writeframes(struct.pack('<h', value))
import pygame
import time

lyrics = []

with open("timed_lyrics.txt", "r", encoding="utf-8") as file:
    for line in file:
        timestamp, text = line.strip().split("|", 1)
        lyrics.append((float(timestamp), text))

pygame.mixer.init()
pygame.mixer.music.load("like_a_stone.mp3")

input("Press Enter to play...")

pygame.mixer.music.play()
start_time = time.perf_counter()

for timestamp, text in lyrics:

    elapsed = time.perf_counter() - start_time
    remaining = timestamp - elapsed

    if remaining > 0:
        time.sleep(remaining)

    print(text)
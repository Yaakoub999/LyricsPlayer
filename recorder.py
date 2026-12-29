import pygame
import keyboard
import time

pygame.mixer.init()

with open("lyrics.txt", "r", encoding="utf-8") as file:
    lyrics = file.read().splitlines()

pygame.mixer.music.load("like_a_stone.mp3")

input("Press Enter to start...")

pygame.mixer.music.play()
start_time = time.perf_counter()

keyboard.wait("space")

elapsed = time.perf_counter() - start_time

print(elapsed)

timestamps = []

for line in lyrics:
    print("Ready for:", line)

    keyboard.wait("space")

    elapsed = time.perf_counter() - start_time

    timestamps.append((elapsed, line))

    print("Recorded!")

with open("timed_lyrics.txt", "w", encoding="utf-8") as file:
    for elapsed, line in timestamps:
        file.write(f"{elapsed:.2f}|{line}\n")
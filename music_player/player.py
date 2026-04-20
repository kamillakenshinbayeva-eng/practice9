import pygame
import os

class MusicPlayer:
    def __init__(self, music_folder):
        
        self.tracks = [f for f in os.listdir(music_folder) 
                      if f.endswith('.mp3') or f.endswith('.wav')]
        self.music_folder = music_folder
        self.current_index = 0
        self.is_playing = False

    def play(self):
        if len(self.tracks) == 0:
            return
        track_path = os.path.join(self.music_folder, self.tracks[self.current_index])
        pygame.mixer.music.load(track_path)
        pygame.mixer.music.play()
        self.is_playing = True

    def stop(self):
        pygame.mixer.music.stop()
        self.is_playing = False

    def next_track(self):
        self.current_index = (self.current_index + 1) % len(self.tracks)
        self.play()

    def prev_track(self):
        self.current_index = (self.current_index - 1) % len(self.tracks)
        self.play()

    def get_current_track(self):
        if self.tracks:
            return self.tracks[self.current_index]
        return "No tracks"
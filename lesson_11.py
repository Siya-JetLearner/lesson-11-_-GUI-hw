import tkinter as tk

def play_song():
    selected_song = song_listbox.get(tk.ANCHOR)
    now_playing_label.config(text=f"Now Playing: {selected_song}")


root = tk.Tk()
root.title("Music Player")


song_listbox = tk.Listbox(root)
songs = ["Song A", "Song B", "Song C", "Song D", "Song E"]
for song in songs:
    song_listbox.insert(tk.END, song)
song_listbox.pack()


play_button = tk.Button(root, text="Play", command=play_song)
play_button.pack()


now_playing_label = tk.Label(root, text="Now Playing: ...")
now_playing_label.pack()


root.mainloop()

import time
import threading
import tkinter as tk
from tkinter import ttk, PhotoImage
import pygame
class Timer:
    def __init__(self):
        self.root = tk.Tk()
        self.root.geometry("600x300")
        self.root.title("Practice Timer")
        self.root.tk.call('wm','iconphoto',self.root._w,PhotoImage(file="timer.png"))

        self.s = ttk.Style()
        #self.s.configure("TNotebook.Tab", font=("Ubuntu",16))
        self.s.configure("TButton", font=("Ubuntu",16))

        self.grid_layout =ttk.Frame(self.root)
        self.grid_layout.pack(pady=10, padx=0)

        ttk.Label(self.grid_layout, text="Timer Length",font=("Ubuntu",16)).grid(row=0, column=0,pady=10, padx=10)
        ttk.Label(self.grid_layout, text="Interval Length",font=("Ubuntu",16)).grid(row=0, column=1,pady=10, padx=10)
        ttk.Label(self.grid_layout, text="Interval Frequency",font=("Ubuntu",16)).grid(row=0, column=2,pady=10, padx=10)

        relief = 'ridge'
        sb_width = 8
        
        sb_font = ("Ubuntu",16)
        self.timer_length = tk.Spinbox( self.grid_layout,from_=0, to=100, width=sb_width, font = sb_font, relief = relief, justify="center")
        self.timer_length.grid(row=1,column=0,pady=10, padx=10)

        self.interval_length = tk.Spinbox( self.grid_layout,from_=0, to=100, width=sb_width, font = sb_font, relief = relief, justify="center")
        self.interval_length.grid(row=1,column=1,pady=10, padx=10)

        self.interval_frequency = tk.Spinbox( self.grid_layout,from_=0, to=100, width=sb_width,font = sb_font, relief = relief, justify="center")
        self.interval_frequency.grid(row=1,column=2,pady=10, padx=10)

        self.start_button = ttk.Button(self.grid_layout,text="Start", command=self.start_timer_thread)
        self.start_button.grid(row=2,column=0,pady=10, padx=10)

        self.stop_button = ttk.Button( self.grid_layout,text="Stop", command=self.stop_timer)
        self.stop_button.grid(row=2,column=1,pady=10, padx=10)

        self.reset_button = ttk.Button( self.grid_layout,text="Reset", command=self.reset_timer)
        self.reset_button.grid(row=2,column=2,pady=10, padx=10)

        
        self.timer_label = ttk.Label(self.root, text=f"{int(self.timer_length.get())}",font=("Ubuntu",48))
        self.timer_label.pack(pady=15)

        self.stopped = False
        self.in_interval = False

        pygame.mixer.init()
        self.timer_sound = pygame.mixer.Sound("timer.wav")

        self.root.mainloop()

    def start_timer_thread(self):
        t = threading.Thread(target=self.start_timer)
        t.start()

    def start_timer(self):
        self.stopped = False

        if not hasattr(self, "full_seconds") or self.full_seconds <= 0:
            self.full_seconds = int(self.timer_length.get())

        interval_length = int(self.interval_length.get())
        interval_frequency = int(self.interval_frequency.get())
        
        elapsed_seconds = 0

        while self.full_seconds >= 0 and not self.stopped:

            minutes, seconds = divmod(self.full_seconds, 60)
            self.timer_label.config(text=f"{minutes:02d}:{seconds:02d}")
            self.root.update()

            time.sleep(1)

            if self.stopped:
                break

            self.full_seconds -= 1
            elapsed_seconds += 1

            if (
                interval_frequency > 0
                and elapsed_seconds % interval_frequency == 0
                and self.full_seconds > 0
            ):
                self.in_interval = True
                self.blink_text(self.timer_label)
                self.timer_sound.play()
                
                for _ in range(interval_length):
                    if self.stopped:
                        self.blink_text(self.timer_label)
                        break

                    time.sleep(1)
                self.in_interval = False
                self.timer_sound.play()
                self.timer_label.config(foreground="black")

    def reset_timer(self):
        self.stopped = True
        self.full_seconds = int(self.timer_length.get())
        minutes, seconds = divmod(self.full_seconds, 60)
        self.timer_label.config(text=f"{minutes:02d}:{seconds:02d}")
        self.root.update()

    def stop_timer(self):
        self.stopped=True

    def blink_text(self, object, colour_index=0):
        flash_colours = ("black", "red")
        object.config(foreground=flash_colours[colour_index])

        if self.in_interval and not self.stopped:
            self.root.after(
                250,
                self.blink_text,
                object,
                1 - colour_index
            )
        else:
            object.config(foreground="black")


 

Timer()
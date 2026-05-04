import tkinter as tk
from tkinter import filedialog, messagebox

import video
import _compression as vc
import numpy as np

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Video Compression")

        tk.Button(root, text="Load Video", command=self.load).pack(pady=5)
        tk.Button(root, text="Run Compression", command=self.run).pack(pady=5)

        self.label = tk.Label(root, text="PSNR:")
        self.label.pack(pady=10)

    def load(self):
        path = filedialog.askopenfilename()
        self.frames = video_utils.load_video(path)
        messagebox.showinfo("Done", f"{len(self.frames)} frames loaded")

    def run(self):
        types = vc.split_frames(self.frames)

        ref = None
        psnr_values = []

        for i, frame in enumerate(self.frames[:20]):  # limit for speed
            yuv = video_utils.rgb_to_yuv(frame)
            y = yuv[:,:,0]

            if types[i] == 'I':
                recon = vc.process_iframe(y)
                ref = recon
            else:
                mv, residual = vc.motion_estimation(y, ref)
                recon = ref + residual

            psnr = vc.calculate_psnr(y, recon)
            psnr_values.append(psnr)

        avg_psnr = np.mean(psnr_values)
        self.label.config(text=f"PSNR: {avg_psnr:.2f} dB")


root = tk.Tk()
app = App(root)
root.mainloop()
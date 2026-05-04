import tkinter as tk
from tkinter import messagebox

import audio
import _compression


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Audio Compression")

        tk.Button(root, text="Generate Audio", command=self.load).pack(pady=5)
        tk.Button(root, text="Compress", command=self.run).pack(pady=5)
        tk.Button(root, text="Plot Signals", command=self.plot).pack(pady=5)

        self.result = tk.Label(root, text="SNR: ")
        self.result.pack(pady=10)

    def load(self):
        self.fs, self.clean, self.noisy = audio.generate_audio()
        messagebox.showinfo("Done", "Audio Generated")

    def run(self):
        spec = _compression.apply_stft(self.noisy, self.fs)

        q = _compression.quantize(spec)
        dq = _compression.dequantize(q)

        encoded = _compression.rle_encode(q)
        decoded = _compression.rle_decode(encoded, q.shape)

        snr = _compression.calculate_snr(
            spec.flatten(),
            decoded.flatten()
        )

        self.result.config(text=f"SNR: {snr:.2f} dB")

    def plot(self):
        audio.plot_signals(self.clean, self.noisy)


root = tk.Tk()
app = App(root)
root.mainloop()
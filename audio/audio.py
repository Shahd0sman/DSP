import numpy as np
import matplotlib.pyplot as plt

def generate_audio():
    fs = 44100
    t = np.linspace(0, 1, fs)

    # clean signal
    clean = np.sin(2 * np.pi * 440 * t)

    # noise
    noise = np.random.normal(0, 0.3, clean.shape)

    # silence
    silence = np.zeros(int(fs * 0.3))

    # combine
    noisy = np.concatenate([clean + noise, silence])

    return fs, clean, noisy

def plot_signals(clean, noisy):
    plt.figure()

    plt.subplot(2,1,1)
    plt.title("Clean Signal")
    plt.plot(clean)

    plt.subplot(2,1,2)
    plt.title("Noisy + Silence Signal")
    plt.plot(noisy)

    plt.tight_layout()
    plt.show()
    
''' def load_audio(filepath):
        sample_rate, data = wavfile.read(filepath)

    # Convert stereo to mono
    if data.ndim == 2:
        data = data[:, 0]

    # Normalize to float between -1 and 1
    if data.dtype == np.int16:
        audio = data.astype(np.float64) / 32767.0
    elif data.dtype == np.int32:
        audio = data.astype(np.float64) / 2147483647.0
    else:
        audio = data.astype(np.float64)

    print(f"Loaded: {filepath}")
    print(f"  Sample rate : {sample_rate} Hz")
    print(f"  Duration    : {len(audio)/sample_rate:.2f} sec")
    print(f"  Samples     : {len(audio):,}")
    return sample_rate, audio '''''
import numpy as np
from scipy.signal import stft

# ===== Transform =====
def apply_stft(signal, fs):
    _, _, Zxx = stft(signal, fs=fs, nperseg=256)
    return np.abs(Zxx)

# ===== Quantization =====
def quantize(data, step=10):
    return np.round(data / step)

def dequantize(data, step=10):
    return data * step

# ===== RLE Encoding =====
def rle_encode(data):
    flat = data.flatten()

    encoded = []
    prev = flat[0]
    count = 1

    for i in range(1, len(flat)):
        if flat[i] == prev:
            count += 1
        else:
            encoded.append((prev, count))
            prev = flat[i]
            count = 1

    encoded.append((prev, count))
    return encoded


def rle_decode(encoded, shape):
    decoded = []

    for value, count in encoded:
        decoded.extend([value] * count)

    return np.array(decoded).reshape(shape)

# ===== Evaluation =====
def calculate_snr(original, reconstructed):
    noise = original - reconstructed
    return 10 * np.log10(np.sum(original**2) / np.sum(noise**2))
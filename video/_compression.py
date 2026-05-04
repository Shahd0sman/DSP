import cv2
import numpy as np

#frame types
def split_frames(frames, gop=10):
    types = []
    for i in range(len(frames)):
        if i % gop == 0:
            types.append('I')
        else:
            types.append('P')
    return types


#Intra frame
def dct_8x8(block):
    return cv2.dct(np.float32(block))

def idct_8x8(block):
    return cv2.idct(block)


def quantize(block, q=10):
    return np.round(block / q)

def dequantize(block, q=10):
    return block * q


def process_iframe(frame):
    h, w = frame.shape
    recon = np.zeros_like(frame)

    for i in range(0, h, 8):
        for j in range(0, w, 8):
            block = frame[i:i+8, j:j+8]
            if block.shape == (8,8):
                d = dct_8x8(block)
                q = quantize(d)
                dq = dequantize(q)
                recon[i:i+8, j:j+8] = idct_8x8(dq)

    return recon

#inter frame
def motion_estimation(curr, ref, block_size=8):
    h, w = curr.shape
    motion_vectors = []
    residual = np.zeros_like(curr)

    for i in range(0, h, block_size):
        for j in range(0, w, block_size):
            curr_block = curr[i:i+block_size, j:j+block_size]
            ref_block = ref[i:i+block_size, j:j+block_size]

            if curr_block.shape != (block_size, block_size):
                continue

            mv = (0, 0)  # simplified (no search)
            motion_vectors.append(mv)

            residual[i:i+block_size, j:j+block_size] = curr_block - ref_block

    return motion_vectors, residual

#rle

def rle_encode(data):
    flat = data.flatten()
    encoded = []

    prev = flat[0]
    count = 1

    for x in flat[1:]:
        if x == prev:
            count += 1
        else:
            encoded.append((prev, count))
            prev = x
            count = 1

    encoded.append((prev, count))
    return encoded

#evalution
def calculate_psnr(original, reconstructed):
    mse = np.mean((original - reconstructed) ** 2)
    if mse == 0:
        return 100
    return 10 * np.log10(255**2 / mse)


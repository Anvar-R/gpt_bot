# compare.py

import numpy as np
from PIL import Image
import cv2
from config import HASH_SIZE

def compute_phash(image_path):
    image = Image.open(image_path).convert("L").resize((HASH_SIZE, HASH_SIZE), Image.ANTIALIAS)
    pixels = np.array(image).flatten()
    avg = pixels.mean()
    bits = ''.join(['1' if p > avg else '0' for p in pixels])
    return bits

def hamming_distance(hash1, hash2):
    return sum(c1 != c2 for c1, c2 in zip(hash1, hash2))

def compare_orb(img1_path, img2_path):
    img1 = cv2.imread(img1_path, 0)
    img2 = cv2.imread(img2_path, 0)
    orb = cv2.ORB_create()
    kp1, des1 = orb.detectAndCompute(img1, None)
    kp2, des2 = orb.detectAndCompute(img2, None)

    if des1 is None or des2 is None:
        return 0, None

    bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    matches = bf.match(des1, des2)
    return len(matches), (img1, kp1, img2, kp2, matches)

def compare_sift(img1_path, img2_path):
    img1 = cv2.imread(img1_path, 0)
    img2 = cv2.imread(img2_path, 0)
    sift = cv2.SIFT_create()
    kp1, des1 = sift.detectAndCompute(img1, None)
    kp2, des2 = sift.detectAndCompute(img2, None)

    if des1 is None or des2 is None:
        return 0, None

    bf = cv2.BFMatcher()
    matches = bf.knnMatch(des1, des2, k=2)
    good = [m for m, n in matches if m.distance < 0.75 * n.distance]
    return len(good), (img1, kp1, img2, kp2, good)

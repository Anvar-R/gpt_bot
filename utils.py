# utils.py

import matplotlib.pyplot as plt
import cv2
import os
import uuid
from config import RESULT_FOLDER

def draw_matches(img1, kp1, img2, kp2, matches, filename):
    result = cv2.drawMatches(img1, kp1, img2, kp2, matches[:20], None, flags=2)
    path = os.path.join(RESULT_FOLDER, filename)
    cv2.imwrite(path, result)
    return path

def plot_comparison(phash_dist, orb_matches, sift_matches):
    import matplotlib.pyplot as plt
    algorithms = ['phash (↓)', 'orb (↑)', 'sift (↑)']
    values = [phash_dist, orb_matches, sift_matches]
    colors = ['blue', 'green', 'orange']

    fig, ax = plt.subplots()
    bars = ax.bar(algorithms, values, color=colors)

    for bar in bars:
        yval = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2.0, yval + 0.2, f'{yval:.0f}', ha='center', va='bottom')

    ax.set_ylabel('Метрика')
    ax.set_title('Сравнение трёх алгоритмов')
    plt.tight_layout()

    filename = f"plot_{uuid.uuid4().hex[:8]}.png"
    path = os.path.join(RESULT_FOLDER, filename)
    plt.savefig(path)
    plt.close()
    return path

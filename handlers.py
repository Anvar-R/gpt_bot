# handlers.py

from telegram import Update, InlineKeyboardMarkup, InlineKeyboardButton, InputFile
from telegram.ext import ContextTypes
from config import IMAGE_FOLDER
from db import save_image, fetch_all_images
from compare import compute_phash, hamming_distance, compare_orb, compare_sift
from utils import draw_matches, plot_comparison
import os
import uuid

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Пришли изображение, и я сравню его тремя алгоритмами.")

async def set_algorithm(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("phash", callback_data="ALG:phash")],
        [InlineKeyboardButton("orb", callback_data="ALG:orb")],
        [InlineKeyboardButton("sift", callback_data="ALG:sift")]
    ]
    await update.message.reply_text("Выбери алгоритм:", reply_markup=InlineKeyboardMarkup(keyboard))

async def algorithm_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    algo = update.callback_query.data.split(":")[1]
    context.user_data["algorithm"] = algo
    await update.callback_query.answer()
    await update.callback_query.edit_message_text(f"Алгоритм установлен: {algo}")

async def handle_image(update: Update, context: ContextTypes.DEFAULT_TYPE):
    photo = update.message.photo[-1]
    file = await photo.get_file()
    file_bytes = await file.download_as_bytearray()
    img_id = str(uuid.uuid4())
    file_path = os.path.join(IMAGE_FOLDER, f"{img_id}.jpg")
    with open(file_path, "wb") as f:
        f.write(file_bytes)

    phash_val = compute_phash(file_path)
    save_image(file_path, phash_val)
    
    best_match = None
    best_dist = float('inf')
    matches_data = []

    for _, db_path, db_hash in fetch_all_images():
        if db_path == file_path:
            continue
        ph_dist = hamming_distance(phash_val, db_hash)
        orb_score, orb_data = compare_orb(file_path, db_path)
        sift_score, sift_data = compare_sift(file_path, db_path)

        matches_data.append((db_path, ph_dist, orb_score, sift_score, orb_data, sift_data))

        if ph_dist < best_dist:
            best_dist = ph_dist
            best_match = (db_path, ph_dist, orb_score, sift_score, orb_data, sift_data)

    if best_match:
        db_path, ph_dist, orb_score, sift_score, orb

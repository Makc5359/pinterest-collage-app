# app.py
from flask import Flask, render_template, send_file, request, jsonify, url_for, abort
import os
import sys
from random_selector import get_random_image
from collage_maker import create_collage
from config import FOLDERS, COLLAGE_SIZE, GRID, STATIC_DIR, FOLDER_DISPLAY_NAMES, PINTEREST_BOARDS
from file_utils import save_uploaded_file, list_images, delete_image, get_thumbnail_path, renumber_images
from pinterest_sync import download_board

app = Flask(__name__)
STATIC_COLLAGE = os.path.join(STATIC_DIR, "collage.jpg")


def print_routes():
    """Выводит таблицу маршрутов в терминал"""
    from flask import __version__ as flask_version
    print("\n" + "=" * 60)
    print(f"🔥 Flask {flask_version} – приложение запущено")
    print("📋 Доступные API маршруты:")
    print("-" * 60)
    for rule in app.url_map.iter_rules():
        methods = ','.join(sorted(rule.methods - {'HEAD', 'OPTIONS'}))
        print(f"  {rule.endpoint:20s} {methods:10s} {rule.rule}")
    print("=" * 60)
    print(f"🌐 Откройте в браузере: http://127.0.0.1:5000")
    print("=" * 60 + "\n")


@app.route("/")
def index():
    paths = [
        get_random_image("poses"),
        get_random_image("models"),
        get_random_image("phots"),
        get_random_image("loca"),
        get_random_image("colors"),
    ]
    create_collage(paths, STATIC_COLLAGE, grid=GRID, collage_size=COLLAGE_SIZE)
    return render_template(
        "index.html",
        collage_url=url_for('static', filename='collage.jpg'),
        folder_display_names=FOLDER_DISPLAY_NAMES
    )


@app.route("/download-collage")
def download_collage():
    """Скачать текущий коллаж"""
    if not os.path.exists(STATIC_COLLAGE):
        paths = [
            get_random_image("poses"),
            get_random_image("models"),
            get_random_image("phots"),
            get_random_image("loca"),
            get_random_image("colors"),
        ]
        create_collage(paths, STATIC_COLLAGE, grid=GRID, collage_size=COLLAGE_SIZE)
    return send_file(
        STATIC_COLLAGE,
        mimetype='image/jpeg',
        as_attachment=True,
        download_name='collage.jpg'
    )


@app.route("/manage")
def manage():
    folders_info = [
        {"key": key, "name": FOLDER_DISPLAY_NAMES[key]}
        for key in FOLDERS.keys()
    ]
    return render_template("manage.html", folders=folders_info)


@app.route("/upload", methods=["POST"])
def upload():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    file = request.files['file']
    category = request.form.get('category')
    if not category or category not in FOLDERS:
        return jsonify({"error": "Invalid category"}), 400
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    folder = FOLDERS[category]
    filename = save_uploaded_file(file, folder, category)
    if filename:
        return jsonify({"success": True, "filename": filename})
    else:
        return jsonify({"error": "File type not allowed"}), 400


@app.route("/list/<category>")
def list_category(category):
    if category not in FOLDERS:
        return jsonify({"error": "Invalid category"}), 404
    folder = FOLDERS[category]
    images = list_images(folder)
    return jsonify({"images": images})


@app.route("/thumbnail/<category>/<filename>")
def thumbnail(category, filename):
    if category not in FOLDERS:
        abort(404)
    folder = FOLDERS[category]
    thumb_path = get_thumbnail_path(folder, filename)
    if not os.path.exists(thumb_path):
        abort(404)
    return send_file(thumb_path, mimetype='image/jpeg')


@app.route("/delete/<category>/<filename>", methods=["DELETE"])
def delete_file(category, filename):
    if category not in FOLDERS:
        return jsonify({"error": "Invalid category"}), 404
    folder = FOLDERS[category]
    delete_image(folder, filename)
    renumber_images(folder, category)
    return jsonify({"success": True})


@app.route("/bulk-delete/<category>", methods=["POST"])
def bulk_delete(category):
    if category not in FOLDERS:
        return jsonify({"error": "Invalid category"}), 404
    data = request.get_json()
    if not data or 'filenames' not in data:
        return jsonify({"error": "No filenames provided"}), 400

    folder = FOLDERS[category]
    filenames = data['filenames']
    for fname in filenames:
        delete_image(folder, fname)
    renumber_images(folder, category)
    return jsonify({"success": True, "deleted": len(filenames)})


@app.route("/sync-all-pinterest", methods=["POST"])
def sync_all_pinterest():
    """Запускает синхронизацию всех 5 папок с соответствующими досками Pinterest."""
    results = {}
    total_downloaded = 0
    for category, board_url in PINTEREST_BOARDS.items():
        folder = FOLDERS[category]
        try:
            downloaded = download_board(board_url, folder)
            results[category] = {"downloaded": downloaded, "error": None}
            total_downloaded += downloaded
        except Exception as e:
            results[category] = {"downloaded": 0, "error": str(e)}

    return jsonify({
        "success": True,
        "total_downloaded": total_downloaded,
        "details": results
    })


if __name__ == "__main__":
    if os.environ.get("WERKZEUG_RUN_MAIN") == "true" or not app.debug:
        print_routes()
    app.run(host="0.0.0.0", port=5000, debug=True)
import sys
import os
from datetime import datetime

from flask import Flask, render_template, request
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# --- Tambahkan base directory (agar folder operations terbaca) ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)

# --- Import dari folder operations ---
from operations import (
    load_csv,
    get_numeric_columns,
    run_linear_regression
)

# --- Flask Setup ---
app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = os.path.join(BASE_DIR, "uploads")
app.config["PLOT_FOLDER"] = os.path.join(BASE_DIR, "static", "plots")

# Buat folder plots jika belum ada
os.makedirs(app.config["PLOT_FOLDER"], exist_ok=True)


# ================================
# ROUTE: HOME PAGE
# ================================
@app.route("/")
def index():
    return render_template("index.html", columns=None, year=datetime.now().year)


# ================================
# ROUTE: UPLOAD FILE CSV
# ================================
@app.route("/upload", methods=["POST"])
def upload():
    try:
        if "dataset" not in request.files:
            return render_template("error.html", message="File tidak ditemukan di request.", year=datetime.now().year)

        file = request.files["dataset"]
        if file.filename == "":
            return render_template("error.html", message="Tidak ada file yang dipilih.", year=datetime.now().year)

        # Simpan file
        filename = file.filename
        file_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        file.save(file_path)

        # Load CSV
        df = load_csv(file_path)
        numeric_columns = get_numeric_columns(df)

        if not numeric_columns:
            return render_template("error.html", message="Tidak ada kolom numerik!", year=datetime.now().year)

        return render_template(
            "index.html",
            columns=numeric_columns,
            filename=filename,
            file_path=file_path,
            year=datetime.now().year
        )

    except Exception as e:
        return render_template("error.html", message=f"Error upload: {e}", year=datetime.now().year)


# ================================
# ROUTE: CALCULATE REGRESSION
# ================================
@app.route("/calculate", methods=["POST"])
def calculate():
    try:
        file_path = request.form.get("file_path")
        x_column = request.form.get("x_column")
        y_column = request.form.get("y_column")

        if not all([file_path, x_column, y_column]):
            return render_template("error.html", message="Input tidak lengkap.", year=datetime.now().year)

        df = load_csv(file_path)

        if x_column not in df.columns or y_column not in df.columns:
            return render_template("error.html", message="Kolom tidak ditemukan!", year=datetime.now().year)

        # Ambil nilai kolom
        x_values = df[x_column].dropna().tolist()
        y_values = df[y_column].dropna().tolist()

        # Samakan panjang jika ada drop NA
        min_len = min(len(x_values), len(y_values))
        x_values = x_values[:min_len]
        y_values = y_values[:min_len]

        # Hitung regresi manual
        result = run_linear_regression(x_values, y_values)
        intercept = result["intercept"]
        slope = result["slope"]
        r2 = result["r2"]
        y_pred = result["y_pred"]

        # Buat plot
        plt.figure(figsize=(7, 4))
        plt.scatter(x_values, y_values, label="Data Asli", alpha=0.7)
        plt.plot(x_values, y_pred, color="yellow", linewidth=2, label="Garis Regresi")
        plt.xlabel(x_column)
        plt.ylabel(y_column)
        plt.title("Scatter Plot + Garis Regresi")
        plt.legend()
        plt.tight_layout()

        # Nama file plot
        plot_filename = f"reg_plot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        plot_full_path = os.path.join(app.config["PLOT_FOLDER"], plot_filename)

        plt.savefig(plot_full_path)
        plt.close()

        plot_relative_path = f"plots/{plot_filename}"

        return render_template(
            "result.html",
            intercept=intercept,
            slope=slope,
            r2=r2,
            x_column=x_column,
            y_column=y_column,
            plot_path=plot_relative_path,
            filename=os.path.basename(file_path),
            year=datetime.now().year
        )

    except Exception as e:
        return render_template("error.html", message=f"Error regresi: {e}", year=datetime.now().year)


# ================================
# RUN FLASK APP
# ================================
if __name__ == "__main__":
    app.run(
        debug=True,
        host="0.0.0.0",
        port=5001
    )

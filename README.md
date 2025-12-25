# T5 GRAMMAR CORRECTION 📝

A lightweight **grammar correction web application** and **CLI tool** built using **Flask** and a **T5 Transformer model**. The project allows users to input sentences or short paragraphs and receive grammatically corrected text in real time via a clean web interface or directly from the terminal.

This project is designed to be **CPU-friendly**, easy to run locally, and suitable for learning or showcasing NLP-powered web applications.

---

## 🚀 Features

* ✅ Grammar correction powered by a **T5 Transformer**
* 🌐 Flask-based **web application**
* 💻 Standalone **CLI tool** for terminal usage
* 🧠 Model loaded **once** for optimal performance
* ✂️ Automatic sentence tokenization & validation
* ⚠️ Input safety limits (max 10 sentences)
* 📋 Copy-to-clipboard functionality in the UI
* 🎨 Clean, responsive frontend (HTML, CSS, JavaScript)

---

## 🧠 Model

* **Model name:** `vennify/t5-base-grammar-correction`
* **Framework:** Hugging Face Transformers
* **Task:** Grammar correction (text-to-text generation)

The model corrects grammar without heavy rewriting, making it suitable for light normalization and sentence-level correction.

---

## 🗂️ Project Structure

```
T5_GRAMMAR_CORRECTION/
│
├── app.py                # Flask web application
├── grammar_model.py      # Grammar correction logic (T5 model)
├── grammar_cli.py        # Terminal-based CLI tool
│
├── templates/
│   └── index.html        # Frontend HTML
│
├── static/
│   ├── style.css         # Styling
│   ├── main.js           # Frontend logic
│   └── images/
│       ├── LOGO_1.png    # App logo variants
│       ├── LOGO_2.png
│       ├── LOGO_3.png
│       ├── LOGO_4.png
│       ├── LOGO_5.png
|       ├── LOGO_6.png
│       └── UI_SCREENSHOT.png
```

---

## 🛠️ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/SHAIMOOM251283/T5_GRAMMAR_CORRECTION
cd T5_GRAMMAR_CORRECTION
```

### 2️⃣ Create & activate a virtual environment

```bash
python -m venv venv

# Linux / macOS
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3️⃣ Install dependencies

```bash
pip install flask transformers torch nltk
```

### 4️⃣ Download NLTK tokenizer data

```python
import nltk

# Required for sentence tokenization
nltk.download('punkt_tab')
```

---

## ▶️ Running the Web App

```bash
python app.py
```

Then open your browser and visit:

```
http://127.0.0.1:5000
```

### Web App Flow

1. User enters text in the textarea
2. Text is sent to the Flask backend via `fetch`
3. The backend validates & tokenizes sentences
4. Each sentence is corrected using the T5 model
5. Corrected output is returned and displayed

---

## 💻 Using the CLI Tool

The CLI tool is **independent of the web app** and is useful for quick testing.

```bash
python grammar_cli.py
```

Example:

```
📖 Welcome to the Grammar Corrector CLI!
Enter a sentence to correct: This sentence are wrong too.
Corrected: This sentence is wrong too.
```

Type `exit` or `quit` to stop.

---

## ⚠️ Input Limitations

* Maximum **10 sentences** per request (web app)
* Prevents performance issues on CPU-only systems
* Empty input is safely handled on both frontend and backend

---

## 🧩 Tech Stack

* **Backend:** Python, Flask
* **NLP:** Hugging Face Transformers, PyTorch, NLTK
* **Frontend:** HTML, CSS, Vanilla JavaScript

---

## 📸 Screenshots

### 🖼️ UI Screenshot

Below is a screenshot of the web interface:

```text
static/images/ui_screenshot.png
```

![T5 Grammar Correction UI](static/images/UI_SCREENSHOT.png)


---

## 🔮 Future Improvements

* Batch processing support
* GPU acceleration option
* Grammar + spelling hybrid correction
* REST API endpoint for external integration
* Docker support

---

## 📄 License

This project is licensed under the MIT License.

---

## 🙌 Acknowledgements

* Hugging Face 🤗 for Transformers
* Google T5 architecture
* Flask community

---
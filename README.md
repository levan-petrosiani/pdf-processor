## **AI PDF Summarizer**

This project is a Python application that uses AI to analyze and summarize the content of PDF files.
It extracts text and tables, generates a concise summary and a list of key topics using the **OpenAI API**, and saves the output as a clean **Markdown file**.

---

### **Features**

* 📄 Extracts **all text** from a PDF.
* 📊 Extracts **all tables** and converts them to Markdown format.
* 🤖 Uses a **Large Language Model (LLM)** to generate a high-quality summary.
* 📝 Outputs a single, easy-to-read **Markdown** file with the summary and tables.

---

### **Setup**

#### 1. Clone the repository

```bash
git clone <your-repo-url>
cd pdf-processor
```

#### 2. Create a virtual environment & install dependencies

```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows

pip install -r requirements.txt
```

#### 3. Set up environment variables

Create a `.env` file in the root folder with:

```env
OPENAI_API_KEY=your_api_key_here
```

---

### **Usage**

Run the script with:

```bash
python src/main.py path/to/your.pdf
```

Example:

```bash
python src/main.py data/sample.pdf
```

Output will be saved in the **`outputs/`** folder as a Markdown file.

---

### **Requirements**

* Python 3.10+
* Java (for Tabula table extraction)
* OpenAI API key



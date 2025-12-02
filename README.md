# Interactive Economics Study Tool (NotebookLM-Inspired)

This project is a **Streamlit-based interactive study tool** designed to help students understand Economics concepts using:
- A chapter PDF (provided in the assignment)
- YouTube video transcripts
- Teacher–Student dialogue simulations
- Automatic video summaries with exam tips

Built using **Python**, **Streamlit**, **OpenAI API**, and **YouTube Transcript API**.

---

## 🚀 Features

### 1. **Teacher–Student Dialogue Mode**
Ask any question related to the chapter or videos. The app generates a conversation-style explanation:
- Student asks a question  
- Teacher responds  
- Multiple dialogue turns  
- Includes **Exam Tips** at the end  

---

### 2. **Video Summary Mode**
Automatically:
- Fetches YouTube transcripts  
- Summarizes long videos  
- Extracts key points  
- Generates exam-focused notes  
- Creates possible exam questions  

---

### 3. **PDF Integration**
Loads your economics chapter PDF and uses its content as context.

---

## 📁 Project Structure

```
interactive-study-tool/
│
├── app.py                # Main Streamlit application
├── chapter.pdf           # Economics chapter provided in the assignment
├── requirements.txt      # List of dependencies
└── venv/                 # Virtual environment (optional)
```

---

## ⚙️ Installation & Setup

### 1. Clone this repository
```
git clone https://github.com/your-username/interactive-study-tool.git
cd interactive-study-tool
```

### 2. Create and activate a virtual environment
```
python -m venv venv
venv\Scripts\activate       # Windows
# OR
source venv/bin/activate     # Mac/Linux
```

### 3. Install dependencies
```
pip install -r requirements.txt
```

### 4. Set your OpenAI API Key
```
setx OPENAI_API_KEY "your_api_key_here"        # Windows
export OPENAI_API_KEY="your_api_key_here"      # Mac/Linux
```

### 5. Run the application
```
streamlit run app.py
```

The app will open in your browser at:
```
http://localhost:8501
```

---

## 🧠 Technologies Used
- Python  
- Streamlit  
- OpenAI API  
- PyPDF2  
- YouTube Transcript API  

---

## 📝 How It Works
1. The PDF is read and indexed.  
2. YouTube transcripts are fetched using video IDs.  
3. When the user asks a question:
   - Context is extracted  
   - A Teacher–Student script is generated  
4. For video summaries:
   - Transcript is chunked and summarized  
   - All summaries are merged into exam notes  

---

## 📸 Screenshots (Add when submitting)
- Home page  
- Dialogue mode output  
- Video summary output  
- Folder structure  

---

## 🤝 Contributing
Pull requests are welcome!  
For major changes, open an issue first to discuss your ideas.

---

## 📄 License
This project is for **educational purposes** as part of a coursework assignment.

---

## 🙌 Acknowledgements
- Python community  
- Streamlit  
- OpenAI  
- YouTube Transcript API  

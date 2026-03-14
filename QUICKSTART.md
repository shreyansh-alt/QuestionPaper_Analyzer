# 🚀 Quick Start Guide

## 1️⃣ Setup (First Time Only)

```bash
# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## 2️⃣ Run the Application

```bash
# Start Streamlit Frontend
streamlit run app.py
```

The app will open in your browser at: `http://localhost:8501`

## 3️⃣ Using the App

### **Mode 1: Analyze Papers** 📈
1. Click "Upload PDF or Image Files"
2. Select your exam papers
3. View topics, importance scores, and visualizations
4. Topics auto-saved for next mode

### **Mode 2: Generate Questions** ❓
1. Topics pre-filled from analysis (or enter manually)
2. Choose number of questions (5-50)
3. Select difficulty level
4. Choose question types
5. Click "Generate Questions"
6. Download as JSON

### **Mode 3: Generate Full Paper** 📝
1. Select topics and total marks
2. Set question distribution percentages
3. Click "Generate Question Paper"
4. View organized question paper
5. Download complete paper

## 4️⃣ Optional: Use FastAPI Backend

```bash
# Terminal 1: Run FastAPI
python backend.py

# Terminal 2: Use app.py normally
streamlit run app.py
```

## 📊 Example Workflow

```
1. Upload exam papers → 
2. Analyze topics → 
3. Select top topics → 
4. Generate practice questions → 
5. Download & Study
```

## ⚡ Key Keyboard Shortcuts

- **R**: Rerun the app
- **C**: Clear cache
- **Q**: Quit Streamlit

## 💾 Output Files

All downloads saved to your Downloads folder:
- `questions.json` - Individual questions
- `question_paper.json` - Complete paper with metadata

## 🎯 Tips & Tricks

✅ **Get Better Results:**
- Upload 3-5 high-quality exam papers
- Use clear, scanned PDFs (not photos)
- Upload all papers at once for analysis

✅ **Question Generation:**
- Start with "mixed" difficulty for variety
- Generate more questions than needed
- Use different question types to break monotony

✅ **Question Papers:**
- Typical distribution: 20% MC, 50% Short, 30% Essay
- Adjust marks based on exam level
- Review generated content before final use

## 🆘 Common Issues

| Issue | Solution |
|-------|----------|
| "No readable text found" | Upload clear PDFs or good quality images |
| "Tesseract not found" | Install Tesseract-OCR or update path in app.py |
| App loads slowly | Large PDFs take time - be patient |
| Questions are generic | They're templates - customize for your needs |

## 📚 File Management

```
exam_predictor/
├── app.py              # Run this file
├── *.json              # Downloaded outputs
└── venv/               # Virtual environment
```

## 🔧 Configuration

**Tesseract OCR (for images):**
- Installed at: `C:\Program Files\Tesseract-OCR`
- Change path in app.py line 22 if different

**Streamlit Settings:**
- Theme: Light/Dark (auto-detected)
- Layout: Wide (for better visualization)

## ⚡ Performance

- Small files (< 10 MB): ~5-10 seconds
- Large files (> 50 MB): ~30-60 seconds
- Question generation: ~2-5 seconds per 10 questions

## 🎓 Educational Tips

1. **For Students:**
   - Analyze last 3 years of papers
   - Focus on frequently tested topics
   - Practice with generated questions

2. **For Teachers:**
   - Analyze your own curriculum
   - Generate student worksheets
   - Create question banks

3. **For Researchers:**
   - Study curriculum trends
   - Analyze question patterns
   - Track topic frequency changes

## 📞 Quick Help

**Need help?**
1. Check README.md for detailed docs
2. Verify all dependencies installed
3. Review the code comments
4. Check Streamlit browser console for errors

## 🎉 You're Ready!

Now you can:
- ✅ Analyze exam papers
- ✅ Predict important topics
- ✅ Generate practice questions
- ✅ Create complete question papers
- ✅ Export and study

**Happy learning!** 📚

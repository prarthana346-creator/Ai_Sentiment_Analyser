# 🤖 AI-Based Sentiment Analyzer

An AI-powered web application that analyzes reviews, comments, feedback, and other text to determine whether the sentiment is **Positive, Negative, or Neutral**.

The project uses a pretrained NLP model from **Hugging Face Transformers** and provides a user-friendly Flask web interface. Analysis results are stored in **MongoDB** and displayed through an interactive dashboard.

---

## ✨ Features

- 🧠 AI-powered sentiment analysis
- 😊 Positive sentiment detection
- 😞 Negative sentiment detection
- 😐 Neutral sentiment detection
- 📊 Confidence score for each prediction
- 💾 MongoDB storage for analyzed statements
- 📈 Sentiment distribution dashboard
- 📝 Recent analysis history
- 🎨 Modern purple-themed user interface
- 📱 Responsive design
- 🌐 Flask-based web application

---

## 🖥️ Application Preview

### 🏠 Dashboard

The dashboard provides an overview of the sentiment analysis system, including:

- Total number of analyzed statements
- Positive statements
- Negative statements
- Neutral statements
- Sentiment distribution
- Recent analysis history

### 🔍 Analyze

Users can enter any statement, review, or feedback and receive an AI-generated sentiment prediction with its confidence score.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Hugging Face Transformers | Natural Language Processing |
| PyTorch | Deep Learning framework |
| Flask | Backend and web application |
| MongoDB | Database |
| PyMongo | MongoDB connectivity |
| HTML5 | Frontend structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend functionality |
| Chart.js | Dashboard visualization |

---

## 🧠 How It Works

The application follows this workflow:

```text
User enters a statement
        ↓
Flask receives the text
        ↓
Hugging Face Transformer Model
        ↓
Sentiment Prediction
        ↓
Positive / Negative / Neutral
        ↓
Confidence Score
        ↓
Store result in MongoDB
        ↓
Display result to user
        ↓
Update Dashboard
# 🌍 Multi-language Course Content Translator Agent

A powerful AI-driven application that enables automatic translation of academic course materials into multiple regional languages while preserving technical accuracy and educational context.

## 🎯 Problem Statement

**Problem Statement No.17** - Multi-language Course Content Translator Agent

The Challenge – A Multi-language Course Content Translator Agent, powered by RAG (Retrieval-Augmented Generation), enables automatic translation of academic course materials into multiple regional languages while preserving technical accuracy and educational context.

It retrieves academic glossaries, curriculum frameworks, and subject-specific terminologies to ensure translations are context-aware and pedagogically sound.

Users can upload notes, presentations, or PDFs and receive translations that maintain the integrity of the original content across languages like Hindi, Marathi, Tamil, Bengali, and more.

The agent promotes inclusive education, removes language barriers, and supports students from diverse linguistic backgrounds.

## ✨ Key Features

### 🔍 RAG-Enhanced Translation
- Retrieves academic glossaries and curriculum frameworks
- Context-aware translations with subject-specific terminology
- Pedagogically sound content preservation

### 🌍 Multi-Language Support
- **Source Languages**: English, Hindi, Marathi, Tamil, Bengali, Telugu, Kannada, Gujarati
- **Target Languages**: Hindi, Marathi, Tamil, Bengali, Telugu, Kannada, Gujarati, English
- Regional language nuances and cultural context adaptation

### 📚 Academic Specialization
- **Subjects**: Mathematics, Science, History, Geography, Literature, Computer Science, Economics, Political Science, Biology, Chemistry, Physics
- **Content Types**: Lecture Notes, Presentation Slides, Textbook Chapters, Assignments, Exam Papers, Study Guides, Research Papers
- **Academic Levels**: Primary School, Secondary School, Higher Secondary, Undergraduate, Postgraduate, PhD/Research

### 📄 Multi-Format Support
- Text input for direct content translation
- Document upload (PDF, DOC, DOCX, TXT, PPT, PPTX)
- Voice input capability for accessibility

### 🔄 Iterative Improvement
- Feedback mechanism for translation refinement
- Cultural context notes and technical accuracy validation
- Glossary of key terms with explanations

## 🛠️ Technology Stack

### Mandatory Technologies
- **IBM Cloud Lite services** / **IBM Granite** (Required)
- **Flask** - Web framework
- **Python** - Backend language

### Additional Technologies
- **HTML/CSS/JavaScript** - Frontend
- **RAG (Retrieval-Augmented Generation)** - AI enhancement
- **File Upload Handling** - Document processing

## 🚀 Installation & Setup

### Prerequisites
- Python 3.7+
- IBM Cloud account with Granite API access

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd nutrition_agent
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   # Create .env file
   echo "GRANITE_API_KEY=your_ibm_granite_api_key" > .env
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the application**
   - Open browser and go to `http://localhost:5000`
   - Navigate to `/form` to start translating

## 📖 Usage Guide

### 1. Home Page (`/`)
- Overview of the translator capabilities
- Supported languages and features
- Quick access to translation form

### 2. Translation Form (`/form`)
- **Language Selection**: Choose source and target languages
- **Subject**: Select academic subject for specialized translation
- **Content Type**: Specify the type of educational content
- **Academic Level**: Choose appropriate education level
- **Content Input**: 
  - Paste text directly in the textarea
  - Upload documents (PDF, DOC, DOCX, etc.)
- **Voice Input**: Use microphone for text input (accessibility feature)

### 3. Translation Results (`/result`)
- **Translated Content**: Main translated text with preserved formatting
- **Glossary**: Key terms with explanations
- **Cultural Context Notes**: Regional language adaptations
- **Technical Accuracy Notes**: Preserved mathematical/scientific notation
- **Feedback Form**: Suggest improvements for iterative refinement

## 🔧 API Integration

### IBM Granite Integration
The application uses IBM Granite API for:
- Context-aware translation generation
- Academic terminology preservation
- RAG-enhanced content retrieval

### RAG Implementation
- Retrieves academic glossaries and curriculum frameworks
- Subject-specific terminology databases
- Regional language variations and cultural context

## 📁 Project Structure

```
nutrition_agent/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── Procfile              # Heroku deployment configuration
├── runtime.txt           # Python runtime specification
├── README.md             # Project documentation
├── static/
│   ├── style.css         # CSS styles
│   └── uploads/          # Uploaded documents storage
├── templates/
│   ├── home.html         # Landing page
│   ├── index.html        # Translation form
│   ├── result.html       # Results display
│   └── feedback.html     # Feedback handling
└── utils/
    └── granite_api.py    # IBM Granite API integration
```

## 🌟 Key Benefits

### For Educators
- **Inclusive Education**: Reach students from diverse linguistic backgrounds
- **Time Efficiency**: Automated translation of course materials
- **Quality Assurance**: Academic accuracy and context preservation

### For Students
- **Language Barrier Removal**: Access to education in native languages
- **Cultural Relevance**: Regionally adapted content
- **Technical Accuracy**: Preserved scientific and mathematical notation

### For Institutions
- **Scalability**: Handle multiple languages and subjects
- **Cost Effectiveness**: Reduce manual translation costs
- **Compliance**: Support for regional language education policies

## 🔮 Future Enhancements

### Planned Features
- **Real-time Collaboration**: Multiple users working on same translation
- **Advanced RAG**: Integration with more academic databases
- **Quality Metrics**: Translation accuracy scoring
- **Batch Processing**: Multiple document translation
- **API Endpoints**: RESTful API for external integrations

### Technical Improvements
- **Document Parsing**: Enhanced PDF and document processing
- **Voice Translation**: Speech-to-speech translation
- **Offline Mode**: Local translation capabilities
- **Mobile App**: Native mobile application

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- IBM Cloud for providing Granite API services
- Educational institutions for domain expertise
- Open source community for supporting libraries

---

**Note**: This application is designed to promote inclusive education and break language barriers in academic environments. It maintains the integrity of educational content while making it accessible to diverse linguistic communities. 
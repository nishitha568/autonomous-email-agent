# Autonomous-Email-Agent
Analysis of emails and gives category of the email.


# 📧 Autonomous Email Agent

An AI-powered Autonomous Email Agent built using Python and Streamlit. The application automatically reads emails, classifies them into categories, and generates intelligent responses using AI.

## 🚀 Features

- 📩 Read incoming emails
- 🤖 AI-based email classification
- ✍️ Automatic email response generation
- 🖥️ Simple Streamlit web interface
- 🔐 Secure Gmail authentication using OAuth 2.0

## 🛠️ Technologies Used

- Python
- Streamlit
- Google Gmail API
- Google OAuth 2.0
- Google Gemini API
- LangChain (if used)

## 📂 Project Structure

```
autonomous-email-agent/
│── agents/
│   ├── classifier.py
│   ├── reader.py
│   └── responder.py
│
│── tools/
│   └── gmail_tool.py
│
│── ui/
│   └── app.py
│
│── main.py
│── requirements.txt
│── README.md
│── .gitignore
```

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/autonomous-email-agent.git
```

### 2. Navigate to the Project Folder

```bash
cd autonomous-email-agent
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows**

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Add Your Credentials

Download your Gmail OAuth credentials and place the file as:

```
credentials.json
```

inside the project folder.

### 7. Run the Application

```bash
streamlit run ui/app.py


## 📸 Output

- Read Gmail messages
- Classify emails automatically
- Generate AI-powered replies
- Interactive Streamlit dashboard

## 🔒 Security

Do not upload the following files to GitHub:

- credentials.json
- token.json
- .env
- venv/
- __pycache__/

## 📈 Future Enhancements

- Email summarization
- Spam detection
- Voice commands
- Multi-language support
- Outlook integration
- Priority-based email handling
- Calendar scheduling
- Attachment analysis

## 👩‍💻 Author

**GVVG Bhavani Nishitha**

**Roll Number:** 23U41A4416

**College:** Dadi Institute of Engineering and Technology


⭐ If you found this project useful, don't forget to star the repository.

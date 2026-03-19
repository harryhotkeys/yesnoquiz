Here’s a clean and professional README you can use for your project:

---

# 📘 PolyGenix – AI-Powered Quiz App

PolyGenix is a simple desktop quiz application built with Python and Tkinter that dynamically generates **yes/no questions about computer technology** using the OpenAI API.

## 🚀 Features

* 🤖 AI-generated questions using OpenAI
* 🧠 Focus on computer technology topics
* ✅ Simple Yes/No answer system
* 📊 Score tracking
* 📈 Progress bar for visual feedback
* 🎨 Themed GUI using `ttkthemes`

---

## 🖥️ Demo Overview

The app displays:

* A generated question
* Two buttons: **Yes** and **No**
* A score label
* A progress bar that fills as you answer questions

---

## 🛠️ Technologies Used

* Python
* Tkinter (GUI)
* ttk & ttkthemes
* OpenAI API (`gpt-3.5-turbo`)

---

## 📦 Installation

1. **Clone the repository**

```bash
git clone https://github.com/yourusername/polygenix.git
cd polygenix
```

2. **Install dependencies**

```bash
pip install openai ttkthemes
```

3. **Add your OpenAI API key**

In the script, replace:

```python
client = openai.OpenAI(api_key = "")
```

with:

```python
client = openai.OpenAI(api_key="your-api-key-here")
```

---

## ▶️ Usage

Run the application:

```bash
python main.py
```

Then:

* Read the generated question
* Click **Yes** or **No**
* Watch your score and progress update in real-time

---

## ⚙️ How It Works

1. The app sends a prompt to OpenAI requesting a yes/no question.
2. The response is parsed into:

   * Question
   * Correct answer
3. The user selects an answer.
4. The app:

   * Updates score
   * Updates progress bar
   * Generates a new question

---

## 📌 Notes

* The app expects the AI response format:

  ```
  Question: <question> | Answer: <yes/no>
  ```
* If the format changes, parsing may break.

---

## 🔮 Future Improvements

* Add multiple-choice questions
* Add difficulty levels
* Timer for each question
* Score history / leaderboard
* Better error handling for API responses

---

## 📄 License

This project is open-source and available under the MIT License.

---

If you want, I can also:

* Improve the code structure (it has a few bugs/inefficiencies)
* Add error handling for the API
* Turn this into a full project with folders + requirements.txt

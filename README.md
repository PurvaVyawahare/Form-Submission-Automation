# 🧪 Automated Form Submission Testing using Selenium

This project demonstrates **end-to-end automated testing** of a sample web form using **Python and Selenium WebDriver**.  
It validates both **positive and negative scenarios**, ensuring that the web form behaves correctly under various input conditions.

---

## 🚀 Project Overview

The automation script interacts with the form available at  
🔗 [Selenium Test Form](https://www.selenium.dev/selenium/web/web-form.html)

It simulates real-world user interactions such as filling in text fields, entering passwords, submitting empty inputs, and testing form stability under different conditions.

---

## ✅ Test Cases Covered

| No. | Test Case | Description | Expected Result |
|-----|------------|-------------|-----------------|
| 1️⃣ | **Valid Form Submission** | Enters valid data in all fields and submits the form | Form should submit successfully |
| 2️⃣ | **Empty Fields Submission** | Leaves all fields blank and clicks submit | Should not submit / show validation error |
| 3️⃣ | **Special Characters Input** | Enters special characters like `@#$%^&*` | Form should handle them safely |
| 4️⃣ | **Long Text Input** | Enters very long text strings | Should accept or limit gracefully |
| 5️⃣ | **Slow Typing Simulation** | Enters text one character at a time with delay | Should remain stable without errors |

---

## ⚙️ Tech Stack

- **Language:** Python 🐍  
- **Automation Tool:** Selenium WebDriver  
- **Browser:** Google Chrome 🌐  
- **Testing Approach:** Black-box UI Testing  

---

## Screenshots

### Form Screen 
![Interface](Screenshots/Form.png)

### Test Case 
![Passed Case](Screenshots/Successful_Submission.png)

###  All Test Cases Result  
![All Test Cases](Screenshots/Output.png)


## 🧩 How to Run the Project

### 1️⃣ Install Dependencies
```bash
pip install selenium
```

### 2️⃣ Set Up ChromeDriver
- Download **ChromeDriver** compatible with your Chrome browser from [ChromeDriver Downloads](https://chromedriver.chromium.org/downloads)
- Place `chromedriver.exe` in your project folder or add it to your system PATH.

### 3️⃣ Run the Script
```bash
python form_submission_test.py
```

### 4️⃣ View Results
Check your terminal/console —  
each test case will print **Pass/Fail** results with descriptive messages.

---

## 📚 Learning Outcomes

- Automating web UI testing using Selenium  
- Writing multiple test cases in Python  
- Performing both positive & negative scenario testing  
- Handling browser interactions like clicks, typing, navigation  
- Validating results using conditional checks  

---

## 🌟 Future Enhancements

- Integrate with **pytest** for structured testing  
- Generate **HTML or text reports** for test results  
- Capture **screenshots** for failed test cases  
- Add **parameterized testing** for data-driven automation  

---

## 👩‍💻 Author

**Purva Vyawahare**  
MCA Student | Aspiring Automation & Flutter Developer  
📧 purvavyawahare@gmail.com  
🔗 [GitHub Profile](https://github.com/purvavyawahare)

---

### 💬 Feedback

If you like this project, give it a ⭐ on GitHub!  
Feel free to fork it and improve upon it — contributions are always welcome!

# Password Strength Checker

A Python-based password strength checker that evaluates a password based on common security requirements.

## Introduction

The Password Strength Checker is a Python program designed to evaluate the strength of a user-provided password. The program checks whether the password satisfies several requirements and classifies it as **Weak, Medium, or Strong**.

## Objectives

* To check the minimum password length.
* To check for uppercase letters.
* To check for lowercase letters.
* To check for numbers.
* To check for special characters.
* To classify passwords as Weak, Medium, or Strong.
* To handle empty password input.

## Features

* Minimum length validation
* Uppercase letter detection
* Lowercase letter detection
* Number detection
* Special character detection
* Weak, Medium, and Strong classification
* Empty password validation
* Simple command-line interface

## Technologies Used

* Python 3
* Visual Studio Code

## How It Works

The program checks five password requirements:

1. At least 8 characters
2. At least one uppercase letter
3. At least one lowercase letter
4. At least one number
5. At least one special character

Each satisfied requirement contributes one point to the password's score.

### Strength Classification

* **Weak:** 0–2 requirements satisfied
* **Medium:** 3–4 requirements satisfied
* **Strong:** 5 requirements satisfied

## Example

### Strong Password

```text
Password: Hello123!

Minimum length (8): True
Uppercase letter:    True
Lowercase letter:    True
Number:              True
Special character:   True

Password Strength: Strong
```

### Weak Password

```text
Password: hello

Password Strength: Weak
```

## How to Run

1. Install Python 3.
2. Download or clone this repository.
3. Open the project folder in Visual Studio Code.
4. Open `main.py`.
5. Open the terminal.
6. Run:

```bash
python main.py
```

7. Enter a password when prompted.

## Project Structure

```text
Password-Strength-Checker/
│
├── main.py
├── README.md
└── screenshots/
    ├── strong_password.png
    ├── medium_password.png
    ├── weak_password.png
    └── empty_password.png
```

## Limitations

This project only evaluates password characteristics based on predefined rules. It does not determine whether a password has appeared in a leaked password database or whether it is resistant to advanced password-cracking techniques.

## Conclusion

The Password Strength Checker successfully evaluates passwords using length, character-case, number, and special-character requirements. The project demonstrates Python programming concepts such as functions, conditional statements, loops, string 

## Screenshots

### Strong Password

<img width="296" height="386" alt="strong_password" src="https://github.com/user-attachments/assets/66c1dfc1-b622-43fe-8ed1-f1aee1346d32" />


### Medium Password

<img width="293" height="395" alt="medium_password" src="https://github.com/user-attachments/assets/c05722a6-709f-4700-a489-5b28f11036d6" />


### Weak Password
<img width="298" height="379" alt="weak_password" src="https://github.com/user-attachments/assets/6fd7c3bf-5e12-4fa1-be2d-bb57b3c8501e" />



### Empty Password Validation
<img width="357" height="219" alt="empty_password" src="https://github.com/user-attachments/assets/7796ee92-b8d8-4425-9bbe-eafb09b7c679" />


processing, Boolean values, and user input validation.


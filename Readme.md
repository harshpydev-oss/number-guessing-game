# 🎮 Number Guessing Game

A colorful terminal-based number guessing game built with Python and the Rich library for beautiful console output.

## 📸 Screenshot

![Number Guessing Game Demo](https://github.com/user-attachments/assets/c8d72aa7-7ac5-4ee1-bb15-dd2dbf57a0c3)

## ✨ Features

- 🎨 Colorful terminal interface using Rich library
- 🎯 Random number generation between 1-100
- 📊 Tracks number of attempts
- 💡 Helpful hints (higher/lower)
- ✅ Input validation
- 🏆 Win celebration message

## 🚀 Installation

1. Clone the repository:
```bash
git clone https://github.com/harshpydev-oss/number-guessing-game.git
cd number-guessing-game
```

2. Install dependencies:
```bash
pip install rich
```

Or using requirements.txt:
```bash
pip install -r requirements.txt
```

## 🎮 How to Play

Run the game:
```bash
python3 number-guessing-game.py
```

1. The game will generate a random number between 1 and 100
2. Enter your guess when prompted
3. The game will tell you if your guess is too high or too low
4. Keep guessing until you find the correct number
5. Try to win in as few attempts as possible!

## 📋 Requirements

- Python 3.6+
- rich library

Create a `requirements.txt` file:
```
rich>=13.0.0
```

## 🛠️ Technologies Used

- **Python 3**: Core programming language
- **Rich**: Terminal formatting and colors

## 🎨 Color Scheme

- Cyan: Input prompts
- Red: "Higher/Lower" hints
- Green: Success messages
- Yellow: Game title

## 📝 Example Output

```
=========== Number Guessing Game ===========
Enter your guess: : 50
It's higher, try again!
Enter your guess: : 75
It's higher, try again!
Enter your guess: : 90
It's lower, try again!
Enter your guess: : 85
It's lower, try again!
Enter your guess: : 80
It's higher, try again!
Enter your guess: : 83
You Win! The number was 83, You guessed the number in 5 tries.
```

## 🤝 Contributing

Contributions are welcome! Feel free to:

1. Fork the repository
2. Create a new branch (`git checkout -b feature/improvement`)
3. Make your changes
4. Commit your changes (`git commit -am 'Add new feature'`)
5. Push to the branch (`git push origin feature/improvement`)
6. Create a Pull Request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 👤 Author

**harshpydev-oss**

- GitHub: [@harshpydev-oss](https://github.com/harshpydev-oss)

## 🌟 Show your support

Give a ⭐️ if you enjoyed playing this game!

## 📮 Feedback

If you have any feedback or suggestions, please open an issue on GitHub.

---

Made with ❤️ and Python
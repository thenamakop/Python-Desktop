# Python-Desktop

Welcome to **Python-Desktop**!  
This repository is a comprehensive collection of my Python code and projects, created during my school courses, college assignments, personal exploration, and side projects. It serves as a portfolio of my Python learning journey, showcasing my skills, growth, and achievements in programming.

Four projects that started here now have their own repositories, with their history: [tictactoe-3d](https://github.com/thenamakop/tictactoe-3d), [telegram-arduino-bots](https://github.com/thenamakop/telegram-arduino-bots), [najjarbattu-bank](https://github.com/thenamakop/najjarbattu-bank) and [grover-search-qiskit](https://github.com/thenamakop/grover-search-qiskit).

---

## 📚 About

This repository includes:
- Python scripts and solutions from various academic courses
- Desktop applications and GUI projects (e.g., using Tkinter, PyQt)
- Data analysis, visualization, and automation scripts
- Notes and documentation for significant projects
- Outcomes and summaries reflecting my learning milestones

---

## 🗂️ Structure

The repository is organized as follows:

```
/
├── class/                    # My work from college courses
│   ├── DA/                   # Data analytics: lab work, assignments, and my mini project (Lab/Mini_Project_Final/)
│   ├── lab/                  # Python lab assignments and exercises
│   ├── Quantum/              # Quantum computing: Grover's search in Qiskit and write-ups
│   └── Sample Papers/        # My solutions to sample papers
├── PY_progs/                 # My own Python programs and scripts
│   ├── Browser/              # Web browsers in PyQt5
│   ├── Code_Snippets/        # Small useful snippets
│   ├── Coffee/               # A coffee-shop ordering prototype (menu, QR code, SMS)
│   ├── Games/                # Small games
│   ├── LearnPython/          # Python and data-structure exercises from my learning
│   ├── Python 5 day program/ # A 5-day Python learning program
│   ├── Telegram_Bot/         # Telegram bots (now also in telegram-arduino-bots)
│   ├── TicTacToe/            # Tic-tac-toe in 3D (now also in tictactoe-3d)
│   ├── WasteWise/            # Waste-collection truck routing for Delhi (early work)
│   └── *.py                  # Single-file programs, from first scripts to a Sudoku generator
├── .env.example              # The environment variables the scripts read (see below)
└── README.md                 # This file
```

> **Note:** Each folder may contain subfolders and additional README files with specific details and outcomes.

---

## 🔑 Environment variables

No keys or passwords are stored in this repository. The scripts that need one read it from an environment variable; `.env.example` lists them. Copy it to `.env` (never committed) or set them in your shell:

| Variable | Used by |
|---|---|
| `TELEGRAM_BOT_TOKEN` | The Telegram bots in `PY_progs/Telegram_Bot/`: a token from `@BotFather` |
| `OPENWEATHER_API_KEY` | The weather bots (`Simple_bot.py`, `bot1.py`): an OpenWeatherMap API key |
| `SINCH_APP_SECRET` | `PY_progs/Coffee/sms_send.py`: a Sinch app secret for sending SMS |
| `MAPBOX_ACCESS_TOKEN` | `PY_progs/WasteWise/WasteWise/Mapbox_script.py`: a Mapbox access token |
| `MYSQL_PASSWORD` | The banking programs (`Najjarbattu_Bank.py`, `BMS.py`): the local MySQL `root` password |

---

## 🚀 Key Outcomes

Through the projects in this repository, I have achieved the following:

- **Python Fundamentals:** Mastered data structures, algorithms, and object-oriented programming
- **Desktop Development:** Gained hands-on experience with GUI frameworks like Tkinter and PyQt
- **Data Skills:** Developed proficiency in data analysis and visualization using libraries such as pandas, numpy, matplotlib, and seaborn
- **Automation:** Built practical automation tools, including web scraping and file management scripts
- **Problem-Solving:** Enhanced my debugging and critical thinking skills
- **Documentation:** Improved my ability to organize and document code effectively

---

## 🛠️ How to Use

1. **Clone the repository:**
   ```bash
   git clone https://github.com/thenamakop/Python-Desktop.git
   ```

2. **Navigate to a folder**
   - For example: `class/lab/` for lab assignments, `PY_progs/Browser/` for browser projects, or `PY_progs/Telegram_Bot/` for the Telegram bot project.

3. **Follow specific instructions**
   - Check for a folder-specific `README.md` or code comments for usage details.

4. **Run Python files**
   - Use your preferred environment (e.g., IDLE, VSCode, PyCharm, or terminal):
     ```bash
     python filename.py
     ```

5. **Install dependencies if needed**
   - Some projects may require dependencies. Check for a `requirements.txt` file or install libraries as specified.

---

## 📝 Technologies Used

- **Python 3.x**
- **GUI Frameworks:** Tkinter, PyQt
- **Data Libraries:** pandas, numpy, matplotlib, seaborn
- **Automation Libraries:** Requests, BeautifulSoup (where applicable)

---

## 📈 Progress Tracking

I will continue to update this repository with new projects, scripts, and insights as I advance in my Python journey.

---

## 🤝 Contributing

This repository is primarily for personal use and archiving. However, I welcome feedback or suggestions!  
Feel free to open an issue if you have ideas to share.

---

## 📬 Contact

For questions or feedback, please reach out via [GitHub Issues](https://github.com/thenamakop/Python-Desktop/issues).

---

Happy Coding! 🐍

# Unlike‑Instagram

Unlike‑Instagram is a small command‑line utility that logs into your Instagram account and automatically unlikes every post you have previously liked.  
The script uses the `instagrapi` library under the hood.

> [!CAUTION]
> Use at your own risk. Instagram may temporarily or permanently ban accounts that perform automated actions. Make sure you are complying with Instagram’s terms of service.

---

## 📦 Installation

I recommend using **uv** to install dependencies.

```bash
# 1️⃣ Install uv (if you haven’t already)
curl -LsSf https://astral.sh/uv/install.sh | sh

# 2️⃣ Clone the repository
git clone https://github.com/Quozul/unlike-instagram.git
cd unlike-instagram

# 3️⃣ Install the project (creates a virtual environment automatically)
uv sync

# 4️⃣ Run the script
uv run main.py -u USERNAME -p PASSWORD
```

---

## 🔧 Usage

```
usage: main.py [-h] [-u USERNAME] [-p PASSWORD]

options:
  -h, --help            show this help message and exit
  -u USERNAME, --username USERNAME
                        Instagram username
  -p PASSWORD, --password PASSWORD
                        Instagram password
```

### Example

```bash
uv run main.py -u myusername -p 'myStrongPassword123'
```

The script will:

1. Log into Instagram with the supplied credentials.
2. Fetch your liked posts in batches of 21 (you can tune the `batch_size` internally if desired).
3. Unlike each post while printing progress.
4. Log out and exit.

The total number of unliked posts will be printed at the end.

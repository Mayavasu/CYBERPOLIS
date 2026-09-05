# TECHNOPOLIS

**Where Every Choice Builds Tomorrow**

Digital micronation. City Life is the main interactive experience: explore fourteen districts from a city overview, make everyday choices, and leave a lasting mark on the city.

## City Life (NiceGUI)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

Open the URL printed in the terminal (default [http://localhost:8080](http://localhost:8080)).

### Citizenship approval

New signups use a **username** + strong **password** (not email). Accounts stay **pending** until the **President** approves them.

Password must include:
- at least 8 characters
- uppercase and lowercase letters
- a number
- a special character

1. Citizen signs up → sees “Request received”
2. The President gets notified in the console (toast + browser notification if allowed)
3. Terminal also prints: `NEW SIGNUP REQUEST`
4. Open `/president/console`, approve or reject

The President account is separate from citizenship. Edit it in `.nicegui/storage-general.json` under `president`, or set:

```bash
export CYBERPOLIS_PRESIDENT_USERNAME='adminowner'
export CYBERPOLIS_PRESIDENT_PASSWORD='your-secret'
export CYBERPOLIS_PRESIDENT_NAME='Your Name'
python main.py
```

### Routes

- `/` — brand entry (Log in / Sign up)
- `/signup` — request citizenship
- `/pending` — waiting for approval
- `/login` — citizen login (approved only)
- `/president/login` — President login (separate from citizens)
- `/president/console` — citizenship approvals
- `/city` — city overview
- `/city/{district_id}` — district scene

Progress (culture, order, innovation, energy) is saved per browser via NiceGUI user storage.

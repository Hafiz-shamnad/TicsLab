# TicsLab

A small web app for sharing files with a team and keeping every version. Built with Next.js and FastAPI.

![Comparing two versions of a file](docs/diff.png)

## What it does

- Create repositories and upload files up to 10 MB
- Keep every version of a file, view it, download it, and compare any two text versions
- Share a repository with others as `read`, `write` or `admin`

![Repositories](docs/dashboard.png)

| Role | View and download | Upload | Delete versions, manage people |
| --- | --- | --- | --- |
| `read` | Yes | | |
| `write` | Yes | Yes | |
| `admin` | Yes | Yes | Yes |

## How it works

| Part | Built with |
| --- | --- |
| Website (`frontend/`) | Next.js 15, TypeScript, Tailwind CSS |
| API (`backend/`) | FastAPI, SQLAlchemy |
| Storage | Files on disk, details in SQLite (or set `DATABASE_URL`) |

The browser only talks to the website, which passes API calls on to the backend. Each upload is stored with its SHA-256 hash, and uploading the same content twice is refused.

## Run it

With Docker:

```bash
git clone https://github.com/Hafiz-shamnad/TicsLab.git
cd TicsLab
docker compose up --build         # http://localhost:3000
```

Or without it, with Python 3.11 or newer and Node.js 20 or newer:

```bash
cd backend
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env              # then set JWT_SECRET_KEY
uvicorn main:app --reload
```

In a second terminal, from the `TicsLab` folder:

```bash
cd frontend
npm install
npm run dev                       # http://localhost:3000
```

## Security

- Passwords are stored as bcrypt hashes; login attempts are limited to 5 a minute
- Every file request checks the user's role in that repository
- File names are cleaned, so an upload can't land outside its repository's folder

## Tests

```bash
cd backend
pip install pytest httpx
pytest
```

## Limits

- People are added through the API (`POST /api/repos/{id}/collaborators`); there is no page for it yet
- A login lasts one hour and then you sign in again

## License

[MIT](LICENSE)

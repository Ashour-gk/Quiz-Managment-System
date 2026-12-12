# CET111 Quiz System

A small quiz web app for the CET111 course, written as one Python file.

Students open the link, enter their name and student ID, and take a timed quiz.
The doctor logs in to create quizzes, add multiple choice, essay and image
questions, set an exam password and attempt limits, publish results, and grade
essay answers. Each student sees their score with a review of every answer.

The app uses only the Python standard library (`http.server`, `sqlite3`, `hmac`,
`base64`), so there is nothing to install. Data lives in one SQLite file next to
the code.

## Files

| File | What it is |
| --- | --- |
| `quiz_system.py` | The whole app: routes, database, HTML and CSS. |
| `main.py` | Two lines that start the app, for hosts that look for `main.py`. |
| `requirements.txt` | Empty on purpose. No third-party packages. |
| `Procfile` | Start command for hosts that read one (Railway). |
| `.python-version` | Pins Python 3.12 for the host. |
| `render.yaml` | Optional one-click config if you deploy on Render. |
| `.gitignore` | Keeps the database and the session key out of git. |

## Run it locally

```bash
python3 quiz_system.py
```

Then open <http://127.0.0.1:8000>.

Default doctor login: admin / admin123

Options: `--port 8080`, `--host 0.0.0.0`, `--no-browser`.

The database is created on first start at `quiz_system.db` next to the script,
with the doctor account and one sample quiz already inside.

## Environment variables

Every setting has a working default, so the app starts with no configuration.

| Variable | Meaning |
| --- | --- |
| `PORT` | Port to listen on. Set by the host. When it is set, the app listens on `0.0.0.0`; otherwise on `127.0.0.1`. |
| `QUIZ_DB` | Full path of the SQLite file. |
| `QUIZ_DATA_DIR` | Folder for the database when `QUIZ_DB` is not set. |
| `QUIZ_SECRET` | Key that signs the session cookie. If unset, a random key is generated once and saved next to the database. |
| `QUIZ_ADMIN_USER` | Doctor username to create or update on startup. Default `admin`. |
| `QUIZ_ADMIN_PASSWORD` | Sets the doctor password on startup. Use this instead of editing the code. |

The app looks for a place to keep the database in this order: `QUIZ_DB`, then
`QUIZ_DATA_DIR`, then `/data` if it exists (a mounted volume), then the app
folder, then the system temp folder. The path it picked is printed at startup.

## Deploy on Railway (recommended)

Railway's free plan keeps the SQLite file on a 0.5 GB volume, so student
attempts survive restarts. It needs no credit card and deploys straight from
your GitHub repo.

1. Push these files to the root of your GitHub repo.
2. Open <https://railway.com> and sign in with GitHub.
3. Click **New Project**, then **Deploy from GitHub repo**, then pick your repo.
4. Click **Deploy Now** and wait for the build to finish. If the log says
   `No start command could be found`, open **Settings**, then **Deploy**, and
   put `python main.py` in **Custom Start Command**, then redeploy.
5. Open the project canvas menu (right-click on desktop, or the command palette)
   and choose **Volume**, connect it to your service, and set the mount path to
   `/data`. This step is easier on a laptop than on a phone.
6. Open your service, go to **Variables**, and add
   `QUIZ_ADMIN_PASSWORD` with a password you choose.
7. Open **Settings**, then **Networking**, then click **Generate Domain**. That
   `*.up.railway.app` link is the one you share.

The app finds `/data` on its own and keeps the database there.

Free plan limits (checked on railway.com and docs.railway.com, December 2026):
$0 per month with $5 of usage credit each month and no credit card; one project
with up to three services; one volume of 0.5 GB; a `*.up.railway.app` domain
(no custom domains on container services); services sleep after 5 to 10 minutes
without traffic and wake on the next request; if the $5 credit runs out, the
service stops until the next billing cycle, and the volume is kept. New
accounts start on a 30-day trial, then you switch to the Free plan on the Plans
page and redeploy.

## Deploy on Render (free, but no disk)

Render's free web service also deploys from GitHub with no card, but it has no
persistent disk on the free plan: every restart, redeploy or spin-down after 15
minutes of inactivity wipes the filesystem, so `quiz_system.db` goes with it.
For a class demo that is workable, because the doctor account and the sample
quiz are seeded again on the next start, but student attempts made before a
spin-down are lost.

1. Open <https://render.com> and sign in with GitHub.
2. Click **+ New**, then **Web Service**, pick your repo, click **Connect**.
3. Language **Python 3**, Build Command `pip install -r requirements.txt`,
   Start Command `python quiz_system.py`, Instance Type **Free**.
4. Add `QUIZ_ADMIN_PASSWORD` under Environment.
5. Click **Create Web Service**.

A persistent disk on Render needs a paid instance (from $7 per month) plus
$0.25 per GB per month for the disk.

## Before you share the link

- Set `QUIZ_ADMIN_PASSWORD`. Without it the doctor login stays `admin` /
  `admin123`, and anyone who finds the link can log in as the doctor.
- The link is public. Only put quizzes in it that you are happy for strangers
  to see if the URL leaks.
- Set an exam password on a quiz if you want to control who starts it.

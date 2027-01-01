# devops-home-lab

My home lab for learning DevOps. I run a small app on an old laptop the way a
company would: deploy it, keep it running, break it and fix it.

The app is `orders-app`, a simple ordering system for a bar. For now it only
serves a menu and a health check.

## How it works now

```mermaid
flowchart LR
    PC[My PC] -->|port 80| NGINX
    subgraph Laptop with Ubuntu Server 24.04
        NGINX[Nginx] -->|127.0.0.1:8080| APP
        APP -->|127.0.0.1:5432| DB[PostgreSQL]
        SYSTEMD[systemd] -->|starts and restarts| APP[orders-app, Python]
        APP -->|logs| J[journal]
    end
```

## What I've done so far

- Deployed the app to `/opt/orders-app`. It runs as its own user, `orders`,
  which can't log in or change the code.
- Wrote a [systemd service](infra/orders-app.service), so the app starts at
  boot and comes back after a crash.
- Tested it by killing the process and rebooting the server.
- Broke it on purpose, found the cause in the logs and wrote a
  [postmortem](incidents/2026-12-28-permission-denied.md).
- Put [Nginx](infra/orders-app.nginx) in front of the app as a reverse proxy.
  The app now listens only on localhost, so port 8080 is closed to the network.
- Stopped the app and broke the Nginx config on purpose, then found both
  causes in the logs.
- Installed PostgreSQL and moved the menu into it, so a price change needs no
  deploy. The app logs in with its own database user, which has no admin
  rights.
- Kept the database password out of Git. It's in a file on the server that only
  root can read. systemd reads it and gives the password to the app.
- Had a real failed deploy, found the cause in the journal and wrote a
  [postmortem](incidents/2026-12-30-failed-deploy.md).
- Wrote a [deploy script](scripts/deploy.sh) after that failed deploy took the
  menu down. One command checks the syntax of the new version, backs up the
  live one, copies the new one and restarts the app. Then it checks `/health`
  and `/menu`, and puts the old version back if something is wrong.

## What I learned

- Restarting fixes a crash, but not a wrong setting.
- A bad file permission can stay hidden until the next restart, so I restart
  and check `/health` after every deploy.
- A 502 from Nginx means it got no good answer from the app, so I check the
  app first.
- I run `nginx -t` before every reload. A failed reload keeps the old config
  running, so the site looks fine until the next restart.
- A 502 means the app is down. A 503 on `/menu` means the app is running but
  can't get the menu from the database.
- `/health` can say ok while customers can't see the menu, so I check both.
- A rollback needs testing too. Mine failed the first time: the new version had
  crashed so often that systemd refused to start the good one.

## Folders

- `app/`: the app code
- `infra/`: the systemd service and the Nginx config
- `scripts/`: the deploy script and the checks
- `runbooks/`: how to deploy and what to do when it fails
- `incidents/`: postmortems

## Next

Database backups with a restore test, basic security, Docker, then CI/CD with
GitHub Actions.

## About this project

The company is simulated and all the data is fake. I used AI (Claude) as a
mentor. It wrote the app code and helped me write the docs. I did the DevOps
work myself: the setup, the service, the tests and the fixes.

# devops-home-lab

My home lab for learning DevOps. I run a small app on an old laptop the way a
company would: deploy it, keep it running, break it and fix it.

The app is `orders-app`, a simple ordering system for a bar. For now it only
serves a menu and a health check.

## How it works now

```mermaid
flowchart LR
    PC[My PC] -->|port 8080| APP
    subgraph Laptop with Ubuntu Server 24.04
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

## What I learned

- Restarting fixes a crash, but not a wrong setting.
- A bad file permission can stay hidden until the next restart, so I restart
  and check `/health` after every deploy.

## Folders

- `app/`: the app code
- `infra/`: the systemd service
- `incidents/`: postmortems

## Next

Nginx and PostgreSQL, then Docker, Jenkins and monitoring.

## About this project

The company is simulated and all the data is fake. I used AI (Claude) as a
mentor. It wrote the app code and helped me write the docs. I did the DevOps
work myself: the setup, the service, the tests and the fixes.

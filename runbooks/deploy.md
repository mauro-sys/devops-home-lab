# Deploy orders-app

## Deploy
1. Commit the change.
2. On the server, from `~/lab`, run `bash scripts/deploy.sh`
3. "Deploy OK" means it worked. Push the commit.

The script checks the syntax, backs up the live app, copies the new code,
restarts the app, then checks /health and /menu. If a check fails, it puts
the old version back.

## Exit codes (`echo $?` right after the script)
| Code | Meaning | What to do |
|---|---|---|
| 0 | Deploy OK | Nothing |
| 1 | Python syntax error, live app not touched | Fix the code |
| 2 | Backup failed, live app not touched | Check disk space and permissions |
| 3 | Copying the new code failed | Restore by hand |
| 4 | The app didn't restart | Restore by hand |
| 5 | Checks failed, rollback was tried | Read the last message |

## "Deploy FAILED"
If the last message says the older version was restarted, the app is up.
Find the reason in the journal:

    journalctl -u orders-app --since "-10 min" --no-pager

## Restore by hand
Don't run deploy.sh again first: it would overwrite the good backup.

    sudo cp /opt/orders-app/orders_app.bak /opt/orders-app/orders_app.py
    sudo systemctl reset-failed orders-app
    sudo systemctl restart orders-app
    curl -i localhost/menu

If /menu still fails, read the journal and check the database:

    systemctl status postgresql@16-main --no-pager
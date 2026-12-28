# orders-app down: permission denied

2026-12-28. I broke this on purpose, to practice.

I restarted orders-app and it didn't come back, so the waiters couldn't
open the app.

I checked the journal with `journalctl -u orders-app` and found
"[Errno 13] Permission denied" on orders_app.py. The file permissions
were 600, so only root could read it. But the app runs as the user
`orders`, so Python couldn't open the file.

I set the permissions back to 644, restarted the app and it worked again.

The app kept running after I changed the permissions. It only went down
when I restarted it. So from now on, after every deploy I'll check the
permissions, restart the app and open /health to make sure it's up.
